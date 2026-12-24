"""Botni Telegramga ulanmasdan, soxta sessiya bilan boshidan oxirigacha tekshirish."""
import itertools
from datetime import datetime

import pytest
from aiogram.client.session.base import BaseSession
from aiogram.methods import AnswerCallbackQuery, EditMessageReplyMarkup, SendMessage
from aiogram.types import CallbackQuery, Chat, Message, Update, User

from hisob.app import B_MINE, B_REPORT, O_COLLECT, O_RESET, O_SUM, build

OWNER_T, F1_T, F2_T = "111:AAA", "222:BBB", "333:CCC"
_ids = itertools.count(1)


class FakeSession(BaseSession):
    def __init__(self):
        super().__init__()
        self.sent: list[tuple[int, int, str, object]] = []  # (bot_id, chat_id, text, markup)

    async def make_request(self, bot, method, timeout=None):
        if isinstance(method, SendMessage):
            self.sent.append((bot.id, method.chat_id, method.text, method.reply_markup))
            return Message(message_id=next(_ids), date=datetime.now(), chat=Chat(id=method.chat_id, type="private"), text=method.text)
        if isinstance(method, (EditMessageReplyMarkup, AnswerCallbackQuery)):
            return True
        raise AssertionError(method)

    async def stream_content(self, *a, **k):
        yield b""

    async def close(self):
        pass


@pytest.fixture
def env(tmp_path):
    s = FakeSession()
    cfg = {"owner_bot_token": OWNER_T, "owner_pin": "9999", "db_path": str(tmp_path / "h.db"),
           "branches": [{"name": "Chorsu", "bot_token": F1_T, "pin": "1111"},
                        {"name": "Markaz", "bot_token": F2_T, "pin": "2222"}]}
    app, dp, bots = build(cfg, session=s)
    by = {b.token: b for b in bots}

    async def say(token, uid, text):
        s.sent.clear()
        u = User(id=uid, is_bot=False, first_name=f"U{uid}")
        m = Message(message_id=next(_ids), date=datetime.now(), chat=Chat(id=uid, type="private"), from_user=u, text=text)
        await dp.feed_update(by[token], Update(update_id=next(_ids), message=m))
        return [t for _, _, t, _ in s.sent]

    async def tap(token, uid, data):
        s.sent.clear()
        u = User(id=uid, is_bot=False, first_name=f"U{uid}")
        msg = Message(message_id=next(_ids), date=datetime.now(), chat=Chat(id=uid, type="private"), text="x")
        cq = CallbackQuery(id=str(next(_ids)), from_user=u, chat_instance="c", message=msg, data=data)
        await dp.feed_update(by[token], Update(update_id=next(_ids), callback_query=cq))
        return [t for _, _, t, _ in s.sent]

    return app, s, say, tap


async def test_full_flow(env):
    app, s, say, tap = env
    OWNER, STAFF1, STAFF2 = 500, 601, 602
    assert "parol" in (await say(OWNER_T, OWNER, "/start"))[0]
    assert "rahbar" in (await say(OWNER_T, OWNER, "9999"))[0]
    await say(F1_T, STAFF1, "/start")
    assert "noto'g'ri" in (await say(F1_T, STAFF1, "2222"))[0]       # boshqa filial PIN i bu botda ishlamaydi
    out = await say(F1_T, STAFF1, "1111")
    assert "Chorsu" in out[0] and any("Yangi xodim" in t for t in out)
    await say(F2_T, STAFF2, "/start"); await say(F2_T, STAFF2, "2222")

    # Chorsu hisobot
    await say(F1_T, STAFF1, B_REPORT)
    await say(F1_T, STAFF1, "4 500 000")                           # umumiy savdo
    assert "ko'p bo'lishi mumkin emas" in (await say(F1_T, STAFF1, "5 mln"))[0]   # terminal > umumiy
    await say(F1_T, STAFF1, "1 mln")
    await say(F1_T, STAFF1, "500000")
    assert "nimaga" in (await say(F1_T, STAFF1, "200 000"))[0]
    assert "tekshiring" in (await say(F1_T, STAFF1, "gaz"))[0]
    out = await tap(F1_T, STAFF1, "rep:ok")
    assert any("qabul qilindi" in t for t in out)
    assert any("Yangi hisobot" in t and "Chorsu" in t for t in out)  # rahbarga keldi
    # ikkinchi kun: eskisiga qo'shiladi
    for v in (B_REPORT, "2 000 000", "0", "0", "0"):
        await say(F1_T, STAFF1, v)
    await tap(F1_T, STAFF1, "rep:ok")
    t = app.ledger.totals(app.order[0])
    assert (t.savdo, t.naqd_pul, t.qoldiq) == (6_500_000, 5_000_000, 4_800_000)

    # Markaz
    for v in (B_REPORT, "1 250 000", "0", "250 000", "0"):
        await say(F2_T, STAFF2, v)
    await tap(F2_T, STAFF2, "rep:ok")

    out = await say(OWNER_T, OWNER, O_SUM)
    assert "7 750 000" in out[0] and "5 800 000" in out[0]   # jami savdo, jami naqd qoldiq

    # rahbar pul oldi
    await say(OWNER_T, OWNER, O_COLLECT)
    await tap(OWNER_T, OWNER, f"col:{app.order[0]}")
    assert "oldingizmi" in (await say(OWNER_T, OWNER, "4 000 000"))[0]
    out = await tap(OWNER_T, OWNER, "colok")
    assert any("800 000" in t for t in out) and any("Rahbar sizdan" in t for t in out)
    assert app.ledger.totals(app.order[0]).qoldiq == 800_000

    # begona odam rahbar botida hech narsa ko'ra olmaydi
    assert "parol" in (await say(OWNER_T, 777, "/start"))[0]
    assert not any("JAMI" in t for t in await say(OWNER_T, 777, O_SUM))
    assert (await tap(OWNER_T, 777, "rsall")) == []

    # xodim o'z hisobini ko'radi
    assert "800 000" in (await say(F1_T, STAFF1, B_MINE))[0]

    # qayta boshlash
    await say(OWNER_T, OWNER, O_RESET)
    out = await tap(OWNER_T, OWNER, "rsall")
    assert any("Yopilgan davr" in t for t in out)
    assert app.ledger.totals(app.order[0]).savdo == 0 and app.ledger.totals(app.order[1]).qoldiq == 0


async def test_bad_number_and_cancel(env):
    app, s, say, tap = env
    await say(F1_T, 1, "/start"); await say(F1_T, 1, "1111")
    await say(F1_T, 1, B_REPORT)
    assert "raqam" in (await say(F1_T, 1, "ko'p"))[0]
    assert "Bekor" in (await say(F1_T, 1, "❌ Bekor qilish"))[0]
    assert app.ledger.totals(app.order[0]).hisobotlar == 0


async def test_owner_cancel_and_branch_reset(env):
    app, s, say, tap = env
    await say(OWNER_T, 5, "/start"); await say(OWNER_T, 5, "9999")
    await say(F1_T, 1, "/start"); await say(F1_T, 1, "1111")
    for v in (B_REPORT, "1 000 000", "0", "0", "0"):
        await say(F1_T, 1, v)
    await tap(F1_T, 1, "rep:ok")
    b = app.order[0]
    eid = app.ledger.recent(b)[0]["id"]
    out = await tap(OWNER_T, 5, f"rec:{b}")
    assert f"#{eid}" in out[0]
    await tap(OWNER_T, 5, f"cx:{eid}")
    out = await tap(OWNER_T, 5, f"cxy:{eid}")
    assert any("bekor qilindi" in t for t in out) and any("Rahbar #" in t for t in out)
    assert app.ledger.totals(b).naqd == 0
    for v in (B_REPORT, "500 000", "0", "0", "0"):
        await say(F1_T, 1, v)
    await tap(F1_T, 1, "rep:ok")
    await tap(OWNER_T, 5, f"rs:{b}")
    await tap(OWNER_T, 5, f"rsy:{b}")
    assert app.ledger.totals(b).naqd == 0


async def test_single_shared_bot(tmp_path):
    """Hamma filialga bitta bot: xodim parol yozadi va shu filialga bog'lanib qoladi."""
    s = FakeSession()
    cfg = {"owner_bot_token": OWNER_T, "owner_pin": "9999", "filial_bot_token": F1_T, "db_path": str(tmp_path / "h.db"),
           "eslatma_soati": "23:30",
           "branches": [{"name": "Chorsu", "pin": "481203"}, {"name": "Markaz", "pin": "593017"}]}
    app, dp, bots = build(cfg, session=s)
    fb = [b for b in bots if b.token == F1_T][0]
    assert len(app.branch_bots) == 1

    async def say(uid, text):
        s.sent.clear()
        u = User(id=uid, is_bot=False, first_name=f"U{uid}")
        m = Message(message_id=next(_ids), date=datetime.now(), chat=Chat(id=uid, type="private"), from_user=u, text=text)
        await dp.feed_update(fb, Update(update_id=next(_ids), message=m))
        return [t for _, _, t, _ in s.sent]

    await say(1, "/start"); assert "Chorsu" in (await say(1, "481203"))[0]
    await say(2, "/start"); assert "Markaz" in (await say(2, "593017"))[0]
    assert "Chorsu" in (await say(1, "/start"))[0]          # qayta kirganda ham o'z filialida qoladi
    for v in (B_REPORT, "1 000 000", "0", "0", "0"):
        await say(2, v)
    s.sent.clear()
    u = User(id=2, is_bot=False, first_name="U2")
    cq = CallbackQuery(id="9", from_user=u, chat_instance="c", data="rep:ok",
                       message=Message(message_id=1, date=datetime.now(), chat=Chat(id=2, type="private"), text="x"))
    await dp.feed_update(fb, Update(update_id=next(_ids), callback_query=cq))
    a, b = app.order
    assert app.ledger.totals(b).naqd == 1_000_000 and app.ledger.totals(a).naqd == 0
    # xodimni o'chirish
    app.ledger.remove_staff(1, fb.id)
    assert "parol" in (await say(1, "/start"))[0]


async def test_missed_days_buttons(env):
    from datetime import date, timedelta
    from hisob.ledger import today
    app, s, say, tap = env
    await say(OWNER_T, 5, "/start"); await say(OWNER_T, 5, "9999")
    await say(F1_T, 1, "/start"); await say(F1_T, 1, "1111")
    b = app.order[0]
    T = date.fromisoformat(today())
    d = lambda n: (T - timedelta(days=n)).isoformat()
    app.ledger.add_report(b, 100, 0, 0, 0, None, 1, "x", kun=d(3))   # 3 kun oldin topshirgan, keyin 2 kun yo'q
    out = await say(F1_T, 1, B_REPORT)
    assert "2 kunlik" in out[0]
    btns = [x.callback_data for row in s.sent[0][3].inline_keyboard for x in row]
    assert btns == [f"kun:{d(2)}", f"kun:{d(1)}", f"kun:{today()}"]
    out = await tap(F1_T, 1, f"kun:{d(2)}")
    y, m_, dd = d(2).split("-")
    assert f"{dd}.{m_}.{y}" in out[0] and "umumiy savdo" in out[0]
    for v in ("1 000 000", "0", "0", "0"):
        out = await say(F1_T, 1, v)
    assert f"Sana: <b>{dd}.{m_}.{y}</b>" in out[0]
    out = await tap(F1_T, 1, "rep:ok")
    assert any("Yana <b>1 kunlik</b>" in t for t in out)              # kechagisi hali qoldi
    assert any("Kechikib kiritildi" in t for t in out)                 # rahbar biladi
    assert app.ledger.day_totals(b, d(2)).naqd == 1_000_000
    assert "Topshirilmagan kunlar" in (await say(F1_T, 1, B_MINE))[0]
    # ikkinchi marta: faqat kecha va bugun qoladi; o'tgan sanani qayta tanlab bo'lmaydi
    await say(F1_T, 1, B_REPORT)
    btns = [x.callback_data for row in s.sent[0][3].inline_keyboard for x in row]
    assert btns == [f"kun:{d(1)}", f"kun:{today()}"]
    assert (await tap(F1_T, 1, f"kun:{d(2)}")) == []                  # alert, yangi xabar yo'q
    out = await tap(F1_T, 1, f"kun:{today()}")
    assert "Bugungi" in out[0]
