"""Bull Meat hisob boti: filial botlari + rahbar boti, bitta jarayonda."""
import asyncio
import json
import logging
from dataclasses import dataclass, field
from html import escape as _escape


def escape(s) -> str:
    return _escape(str(s), quote=False)

from aiogram import Bot, Dispatcher, F, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import CommandStart, Command, Filter, StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton,
                           Message, ReplyKeyboardMarkup, TelegramObject)

from . import texts
from .ledger import Ledger, now, today
from .money import fmt, parse_amount

log = logging.getLogger("hisob")

# ---------- tugmalar ----------
B_REPORT, B_MINE = "📝 Kunlik hisobot", "📊 Mening hisobim"
O_SUM, O_BRANCHES, O_COLLECT, O_TODAY, O_RESET = "📊 Umumiy hisob", "🏪 Filiallar", "💵 Pul oldim", "📅 Bugun", "🔄 Qayta boshlash"
CANCEL = "❌ Bekor qilish"


def kb(*rows: list[str]) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(keyboard=[[KeyboardButton(text=t) for t in r] for r in rows], resize_keyboard=True)


BRANCH_MENU = kb([B_REPORT], [B_MINE])
OWNER_MENU = kb([O_SUM, O_BRANCHES], [O_COLLECT, O_TODAY], [O_RESET])
CANCEL_KB = kb([CANCEL])


def ikb(*rows: list[tuple[str, str]]) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=t, callback_data=d) for t, d in r] for r in rows])


class Pin(StatesGroup):
    wait = State()


class Report(StatesGroup):
    day = State()
    naqd = State()
    terminal = State()
    click = State()
    xarajat = State()
    note = State()
    confirm = State()


class Collect(StatesGroup):
    amount = State()
    confirm = State()


# ---------- ilova ----------
@dataclass
class App:
    ledger: Ledger
    owner_bot: Bot
    owner_pin: str
    branch_bots: dict[int, Bot] = field(default_factory=dict)          # bot_id -> Bot
    bot_branches: dict[int, dict[str, int]] = field(default_factory=dict)  # bot_id -> {pin: branch_id}
    order: list[int] = field(default_factory=list)                     # filiallar tartibi
    reminder: str | None = None                                        # "23:30"

    def names(self) -> list[tuple[int, str]]:
        return [(b, self.ledger.branch_name(b)) for b in self.order]

    async def to_owners(self, text: str, markup=None):
        for uid in self.ledger.owners():
            try:
                await self.owner_bot.send_message(uid, text, reply_markup=markup)
            except Exception as e:  # foydalanuvchi botni bloklagan bo'lishi mumkin
                log.warning("owner %s: %s", uid, e)

    async def to_branch(self, branch_id: int, text: str):
        for uid, bot_id in self.ledger.branch_staff(branch_id):
            bot = self.branch_bots.get(bot_id)
            if bot:
                try:
                    await bot.send_message(uid, text)
                except Exception as e:
                    log.warning("staff %s: %s", uid, e)


class BotIs(Filter):
    def __init__(self, ids: set[int]):
        self.ids = ids

    async def __call__(self, event: TelegramObject, bot: Bot) -> bool:
        return bot.id in self.ids


def dmy(day: str) -> str:
    """'2026-12-15' -> '15.12.2026'"""
    y, mo, d = day.split("-")
    return f"{d}.{mo}.{y}"


def user_name(m: Message | CallbackQuery) -> str:
    u = m.from_user
    return (u.full_name or u.username or str(u.id)) if u else "?"


# =====================================================================
#                              FILIAL BOTI
# =====================================================================
def branch_router(app: App) -> Router:
    r = Router(name="filial")
    r.message.filter(BotIs(set(app.branch_bots)))
    r.callback_query.filter(BotIs(set(app.branch_bots)))
    L = app.ledger

    def my_branch(m, bot: Bot) -> int | None:
        return L.staff_branch(m.from_user.id, bot.id)

    @r.message(CommandStart())
    async def start(m: Message, bot: Bot, state: FSMContext):
        await state.clear()
        b = my_branch(m, bot)
        if b:
            await m.answer(f"Assalomu alaykum! Siz <b>{escape(L.branch_name(b))}</b> xodimisiz.", reply_markup=BRANCH_MENU)
            return
        await state.set_state(Pin.wait)
        await m.answer("Assalomu alaykum! 👋\nFilialingizning <b>parolini</b> yozing (rahbaringiz beradi).\nBir marta yozasiz, keyin bot sizni shu filialga bog'lab qo'yadi.")

    @r.message(Pin.wait)
    async def pin(m: Message, bot: Bot, state: FSMContext):
        b = app.bot_branches.get(bot.id, {}).get((m.text or "").strip())
        if not b:
            n = (await state.get_data()).get("tries", 0) + 1
            if n >= 5:
                await state.clear()
                await m.answer("Parol 5 marta noto'g'ri kiritildi. Rahbaringizga murojaat qiling.")
            else:
                await state.update_data(tries=n)
                await m.answer("Parol noto'g'ri. Qaytadan yozing.")
            return
        await state.clear()
        L.add_staff(m.from_user.id, bot.id, b, user_name(m))
        name = L.branch_name(b)
        await m.answer(f"✅ Siz <b>{escape(name)}</b> filialiga ulandingiz.\nHar kuni «{B_REPORT}» tugmasini bosib hisobot kiriting.",
                       reply_markup=BRANCH_MENU)
        await app.to_owners(f"👤 Yangi xodim ulandi: {escape(user_name(m))} → 🏪 {escape(name)}")

    @r.message(F.text == CANCEL)
    @r.message(Command("bekor"))
    async def cancel(m: Message, state: FSMContext):
        await state.clear()
        await m.answer("Bekor qilindi.", reply_markup=BRANCH_MENU)

    @r.message(F.text == B_MINE)
    async def mine(m: Message, bot: Bot, state: FSMContext):
        await state.clear()
        b = my_branch(m, bot)
        if not b:
            await m.answer("Avval /start bosib, filial parolini kiriting.")
            return
        text = texts.card(L.branch_name(b), L.totals(b), L.reset_at(b))
        missing = L.missing_days(b)
        if missing:
            text += (f"\n\n❗ <b>Topshirilmagan kunlar:</b> " + ", ".join(dmy(x)[:5] for x in missing)
                     + f"\n«{B_REPORT}» ni bosib, sanani tanlab kiriting.")
        await m.answer(text, reply_markup=BRANCH_MENU)

    @r.message(F.text == B_REPORT)
    async def report(m: Message, bot: Bot, state: FSMContext):
        await state.clear()
        b = my_branch(m, bot)
        if not b:
            await m.answer("Avval /start bosib, filial parolini kiriting.")
            return
        await state.update_data(branch=b)
        missing = L.missing_days(b)
        if not missing:
            return await ask_first(m, state, today())
        await state.set_state(Report.day)
        rows = [[(f"⚠️ {dmy(d)} — topshirilmagan", f"kun:{d}")] for d in missing]
        rows.append([(f"📅 Bugun, {dmy(today())}", f"kun:{today()}")])
        await m.answer(f"❗ Sizda <b>{len(missing)} kunlik</b> hisobot topshirilmagan.\n"
                       "Qaysi kun uchun hisobot kiritasiz? Sanani tanlang 👇", reply_markup=ikb(*rows))
        await m.answer("Bekor qilish uchun pastdagi tugmani bosing.", reply_markup=CANCEL_KB)

    async def ask_first(m: Message, state: FSMContext, day: str):
        await state.update_data(kun=day)
        await state.set_state(Report.naqd)
        label = "Bugungi" if day == today() else f"<b>{dmy(day)}</b> kungi"
        await m.answer(f"1/4 🧾 {label} <b>umumiy savdo</b> qancha? Naqd, terminal va Click <b>hammasi birga</b>.\n"
                       "Masalan: <code>2 500 000</code> yoki <code>2,5 mln</code>", reply_markup=CANCEL_KB)

    @r.callback_query(Report.day, F.data.startswith("kun:"))
    async def pick_day(c: CallbackQuery, state: FSMContext):
        day = c.data[4:]
        b = (await state.get_data())["branch"]
        if day != today() and day not in L.missing_days(b):
            await c.answer("Bu sana uchun hisobot allaqachon bor yoki sana eskirgan.", show_alert=True)
            return
        await c.message.edit_reply_markup(reply_markup=None)
        await c.answer()
        await ask_first(c.message, state, day)

    @r.message(Report.day)
    async def day_text(m: Message):
        await m.answer("Yuqoridagi sanalardan birini bosing 👆 yoki «❌ Bekor qilish».")

    steps = [
        (Report.naqd, "naqd", Report.terminal, "2/4 💳 Shundan <b>terminal</b> orqali qancha? (bo'lmasa 0)"),
        (Report.terminal, "terminal", Report.click, "3/4 📱 Shundan <b>Click / online</b> qancha? (bo'lmasa 0)"),
        (Report.click, "click", Report.xarajat, "4/4 ➖ <b>Xarajat</b> qancha? (bo'lmasa 0)"),
    ]
    for st, key, nxt, question in steps:
        def make(key=key, nxt=nxt, question=question):
            async def h(m: Message, state: FSMContext):
                v = parse_amount(m.text or "")
                if v is None:
                    await m.answer("Faqat summani raqam bilan yozing, masalan: <code>1 250 000</code>")
                    return
                if key in ("terminal", "click"):
                    d = await state.get_data()
                    used = d.get("terminal", 0) if key == "click" else 0
                    if used + v > d["naqd"]:
                        await m.answer(f"⚠️ Terminal va Click birga umumiy savdodan ({fmt(d['naqd'])}) ko'p bo'lishi mumkin emas. "
                                       "Qaytadan yozing yoki ❌ bilan bekor qilib, boshidan kiriting.")
                        return
                await state.update_data(**{key: v})
                await state.set_state(nxt)
                await m.answer(question)
            return h
        r.message(st)(make())

    @r.message(Report.xarajat)
    async def xarajat(m: Message, state: FSMContext):
        v = parse_amount(m.text or "")
        if v is None:
            await m.answer("Faqat summani raqam bilan yozing, masalan: <code>150 000</code>")
            return
        await state.update_data(xarajat=v, note=None)
        if v > 0:
            await state.set_state(Report.note)
            await m.answer("📝 Xarajat nimaga ketdi? Qisqa yozing (masalan: <i>gaz, ish haqi, paket</i>).")
        else:
            await show_preview(m, state)

    @r.message(Report.note)
    async def note(m: Message, state: FSMContext):
        await state.update_data(note=(m.text or "").strip()[:200])
        await show_preview(m, state)

    async def show_preview(m: Message, state: FSMContext):
        await state.set_state(Report.confirm)
        await m.answer(texts.report_preview(await state.get_data()),
                       reply_markup=ikb([("✅ Tasdiqlash", "rep:ok"), ("❌ Bekor", "rep:no")]))

    @r.callback_query(Report.confirm, F.data.in_({"rep:ok", "rep:no"}))
    async def confirm(c: CallbackQuery, state: FSMContext):
        d = await state.get_data()
        await state.clear()
        await c.message.edit_reply_markup(reply_markup=None)
        if c.data == "rep:no":
            await c.message.answer("Hisobot bekor qilindi.", reply_markup=BRANCH_MENU)
            return await c.answer()
        b = d["branch"]
        kun = d.get("kun") or today()
        eid = L.add_report(b, d["naqd"], d["terminal"], d["click"], d["xarajat"], d.get("note"), c.from_user.id, user_name(c), kun)
        t = L.totals(b)
        left = L.missing_days(b)
        tail = (f"\n\n❗ Yana <b>{len(left)} kunlik</b> hisobot qoldi: " + ", ".join(dmy(x)[:5] for x in left)
                + f". «{B_REPORT}» ni bosib kiriting.") if left else ""
        await c.message.answer(f"✅ {dmy(kun)} uchun hisobot qabul qilindi. Rahmat!\n\n" + texts.card(L.branch_name(b), t) + tail,
                               reply_markup=BRANCH_MENU)
        late = f"\n⚠️ <b>Kechikib kiritildi:</b> {dmy(kun)} kungi hisobot" if kun != today() else ""
        await app.to_owners(
            f"📥 <b>Yangi hisobot</b> · {escape(L.branch_name(b))}\n👤 {escape(user_name(c))} · {now():%d.%m.%Y %H:%M}{late}\n\n"
            + texts.report_preview(d).split("\n", 1)[1]
            + "\n\n<b>Davr bo'yicha jami:</b>\n" + texts.card(L.branch_name(b), t).split("\n", 1)[1],
            ikb([("↩️ Bu hisobotni bekor qilish", f"cx:{eid}")]))
        await c.answer("Saqlandi")

    @r.callback_query(F.data.startswith("rep:"))
    @r.callback_query(F.data.startswith("kun:"))
    async def stale(c: CallbackQuery):
        await c.answer("Bu hisobot eskirgan. Qaytadan kiriting.", show_alert=True)

    @r.message()
    async def fallback(m: Message, bot: Bot):
        if my_branch(m, bot):
            await m.answer("Quyidagi tugmalardan birini tanlang 👇", reply_markup=BRANCH_MENU)
        else:
            await m.answer("Boshlash uchun /start bosing.")

    return r


# =====================================================================
#                              RAHBAR BOTI
# =====================================================================
def owner_router(app: App) -> Router:
    r = Router(name="rahbar")
    r.message.filter(BotIs({app.owner_bot.id}))
    r.callback_query.filter(BotIs({app.owner_bot.id}))
    L = app.ledger

    def branches_kb(prefix: str) -> InlineKeyboardMarkup:
        return ikb(*[[(f"{n} · {fmt(L.totals(b).qoldiq)}", f"{prefix}:{b}")] for b, n in app.names()])

    @r.message(CommandStart())
    async def start(m: Message, state: FSMContext):
        await state.clear()
        if L.is_owner(m.from_user.id):
            await m.answer("Assalomu alaykum! Bull Meat hisob boti 👋", reply_markup=OWNER_MENU)
            return
        await state.set_state(Pin.wait)
        await m.answer("Rahbar <b>parolini</b> yozing.")

    @r.message(Pin.wait)
    async def pin(m: Message, state: FSMContext):
        if (m.text or "").strip() != app.owner_pin:
            n = (await state.get_data()).get("tries", 0) + 1
            if n >= 5:
                await state.clear()
                await m.answer("Parol 5 marta noto'g'ri kiritildi.")
            else:
                await state.update_data(tries=n)
                await m.answer("Parol noto'g'ri.")
            return
        await state.clear()
        L.add_owner(m.from_user.id, user_name(m))
        await m.answer("✅ Siz rahbar sifatida ulandingiz. Barcha hisobotlar shu yerga keladi.", reply_markup=OWNER_MENU)

    async def stranger(e: Message | CallbackQuery) -> bool:
        return not L.is_owner(e.from_user.id)

    @r.message(stranger)
    async def not_owner(m: Message):
        await m.answer("Boshlash uchun /start bosing.")

    @r.callback_query(stranger)
    async def not_owner_cb(c: CallbackQuery):
        await c.answer("Ruxsat yo'q", show_alert=True)

    @r.message(F.text == CANCEL)
    @r.message(Command("bekor"))
    async def cancel(m: Message, state: FSMContext):
        await state.clear()
        await m.answer("Bekor qilindi.", reply_markup=OWNER_MENU)

    @r.message(F.text == O_SUM)
    async def total(m: Message, state: FSMContext):
        await state.clear()
        await m.answer(texts.summary([(n, L.totals(b)) for b, n in app.names()]), reply_markup=OWNER_MENU)

    @r.message(F.text == O_TODAY)
    async def today(m: Message, state: FSMContext):
        await state.clear()
        day = now().strftime("%Y-%m-%d")
        rows = [(n, L.day_totals(b, day)) for b, n in app.names()]
        missing = [n for n, t in rows if t.hisobotlar == 0]
        text = texts.summary(rows, f"📅 Bugun, {now():%d.%m.%Y}")
        if missing:
            text += "\n\n⏳ <b>Hisobot bermaganlar:</b>\n" + "\n".join(f"• {escape(n)}" for n in missing)
        old = [(n, L.missing_days(b)) for b, n in app.names()]
        old = [(n, ds) for n, ds in old if ds]
        if old:
            text += "\n\n⚠️ <b>Oldingi kunlardan topshirilmaganlar:</b>\n" + "\n".join(
                f"• {escape(n)}: " + ", ".join(dmy(x)[:5] for x in ds) for n, ds in old)
        await m.answer(text, reply_markup=OWNER_MENU)

    @r.message(F.text == O_BRANCHES)
    async def branches(m: Message, state: FSMContext):
        await state.clear()
        await m.answer("Filialni tanlang (yonida naqd qoldiq):", reply_markup=branches_kb("br"))

    @r.callback_query(F.data.startswith("br:"))
    async def branch(c: CallbackQuery):
        b = int(c.data[3:])
        await c.message.answer(texts.card(L.branch_name(b), L.totals(b), L.reset_at(b)),
                               reply_markup=ikb([("💵 Pul oldim", f"col:{b}"), ("📋 Yozuvlar", f"rec:{b}")],
                                                [("👥 Xodimlar", f"st:{b}"), ("🔄 Qayta boshlash", f"rs:{b}")]))
        await c.answer()

    @r.callback_query(F.data.startswith("rec:"))
    async def records(c: CallbackQuery):
        b = int(c.data[4:])
        rows = L.recent(b, 10)
        if not rows:
            await c.message.answer("Bu davrda yozuv yo'q.")
            return await c.answer()
        await c.message.answer(f"📋 <b>{escape(L.branch_name(b))}</b> · oxirgi yozuvlar:\n\n" + "\n".join(texts.entry_line(e) for e in rows),
                               reply_markup=ikb(*[[(f"↩️ #{e['id']} ni bekor qilish", f"cx:{e['id']}")] for e in rows[:5]]))
        await c.answer()

    @r.callback_query(F.data.startswith("st:"))
    async def staff(c: CallbackQuery):
        b = int(c.data[3:])
        rows = L.branch_staff_full(b)
        if not rows:
            await c.message.answer("Bu filialga hali xodim ulanmagan.")
            return await c.answer()
        await c.message.answer(f"👥 <b>{escape(L.branch_name(b))}</b> xodimlari:\n" + "\n".join(f"• {escape(n)}" for _, _, n in rows)
                               + "\n\nIshdan ketgan xodimni o'chirsangiz, u boshqa hisobot kirita olmaydi.",
                               reply_markup=ikb(*[[(f"🗑 {n}", f"sd:{b}:{u}:{bi}")] for u, bi, n in rows]))
        await c.answer()

    @r.callback_query(F.data.startswith("sd:"))
    async def staff_del(c: CallbackQuery):
        _, b, u, bi = c.data.split(":")
        L.remove_staff(int(u), int(bi))
        await c.message.edit_reply_markup(reply_markup=None)
        await c.message.answer("🗑 Xodim o'chirildi. U qayta kirishi uchun filial parolini bilishi kerak, kerak bo'lsa parolni almashtiring.")
        await c.answer()

    # ----- yozuvni bekor qilish -----
    @r.callback_query(F.data.startswith("cx:"))
    async def cancel_ask(c: CallbackQuery):
        e = L.entry(int(c.data[3:]))
        if not e or e["cancelled"]:
            return await c.answer("Bu yozuv allaqachon bekor qilingan.", show_alert=True)
        await c.message.answer(f"Rostdan bekor qilasizmi?\n{texts.entry_line(e)}",
                               reply_markup=ikb([("Ha, bekor qilish", f"cxy:{e['id']}"), ("Yo'q", "noop")]))
        await c.answer()

    @r.callback_query(F.data.startswith("cxy:"))
    async def cancel_yes(c: CallbackQuery):
        eid = int(c.data[4:])
        e = L.entry(eid)
        await c.message.edit_reply_markup(reply_markup=None)
        if not e or not L.cancel(eid):
            return await c.answer("Allaqachon bekor qilingan.", show_alert=True)
        b = e["branch_id"]
        await c.message.answer(f"↩️ #{eid} bekor qilindi.\n\n" + texts.card(L.branch_name(b), L.totals(b)))
        await app.to_branch(b, f"↩️ Rahbar #{eid} yozuvni bekor qildi:\n{texts.entry_line(e)}\nKerak bo'lsa, qaytadan to'g'ri kiriting.")
        await c.answer()

    @r.callback_query(F.data == "noop")
    async def noop(c: CallbackQuery):
        await c.message.edit_reply_markup(reply_markup=None)
        await c.answer("Bekor qilindi")

    # ----- pul oldim -----
    @r.message(F.text == O_COLLECT)
    async def collect(m: Message, state: FSMContext):
        await state.clear()
        await m.answer("Qaysi filialdan pul oldingiz?", reply_markup=branches_kb("col"))

    @r.callback_query(F.data.startswith("col:"))
    async def collect_branch(c: CallbackQuery, state: FSMContext):
        b = int(c.data[4:])
        await state.set_state(Collect.amount)
        await state.update_data(branch=b)
        await c.message.answer(f"🏪 <b>{escape(L.branch_name(b))}</b>\nNaqd qoldiq: {fmt(L.totals(b).qoldiq)}\n\n"
                               "💵 Qancha pul oldingiz? Summani yozing.", reply_markup=CANCEL_KB)
        await c.answer()

    @r.message(Collect.amount)
    async def collect_amount(m: Message, state: FSMContext):
        v = parse_amount(m.text or "")
        if not v:
            await m.answer("Summani raqam bilan yozing, masalan: <code>5 000 000</code>")
            return
        b = (await state.get_data())["branch"]
        await state.update_data(amount=v)
        await state.set_state(Collect.confirm)
        warn = ""
        if v > L.totals(b).qoldiq:
            warn = f"\n⚠️ Bu filialdagi qoldiqdan ({fmt(L.totals(b).qoldiq)}) ko'p. Qoldiq manfiy bo'ladi."
        await m.answer(f"🏪 {escape(L.branch_name(b))} dan <b>{fmt(v)}</b> oldingizmi?{warn}",
                       reply_markup=ikb([("✅ Ha", "colok"), ("❌ Yo'q", "colno")]))

    @r.callback_query(Collect.confirm, F.data.in_({"colok", "colno"}))
    async def collect_confirm(c: CallbackQuery, state: FSMContext):
        d = await state.get_data()
        await state.clear()
        await c.message.edit_reply_markup(reply_markup=None)
        if c.data == "colno":
            await c.message.answer("Bekor qilindi.", reply_markup=OWNER_MENU)
            return await c.answer()
        b = d["branch"]
        eid = L.add_collection(b, d["amount"], None, c.from_user.id, user_name(c))
        t = L.totals(b)
        await c.message.answer(f"✅ Yozildi (#{eid}).\n\n" + texts.card(L.branch_name(b), t), reply_markup=OWNER_MENU)
        await app.to_branch(b, f"✅ Rahbar sizdan <b>{fmt(d['amount'])}</b> oldi.\n💰 Filialdagi naqd qoldiq: <b>{fmt(t.qoldiq)}</b>")
        await c.answer("Saqlandi")

    # ----- qayta boshlash -----
    warn = ("\n\n⚠️ Savdo, xarajat va filiallardagi naqd qoldiq <b>0 dan boshlanadi</b>. "
            "Avval filiallardan olgan pulingizni «💵 Pul oldim» orqali kiriting. Eski yozuvlar o'chmaydi, arxivda qoladi.")

    @r.message(F.text == O_RESET)
    async def reset(m: Message, state: FSMContext):
        await state.clear()
        await m.answer("🔄 <b>Barcha filiallar</b> hisobini nolga tushirasizmi?" + warn,
                       reply_markup=ikb([("Ha, hammasini qayta boshlash", "rsall")], [("Yo'q", "noop")]))

    @r.callback_query(F.data.startswith("rs:"))
    async def reset_one(c: CallbackQuery):
        b = int(c.data[3:])
        await c.message.answer(f"🔄 <b>{escape(L.branch_name(b))}</b> hisobini nolga tushirasizmi?" + warn,
                               reply_markup=ikb([("Ha, qayta boshlash", f"rsy:{b}")], [("Yo'q", "noop")]))
        await c.answer()

    @r.callback_query(F.data == "rsall")
    @r.callback_query(F.data.startswith("rsy:"))
    async def reset_yes(c: CallbackQuery):
        await c.message.edit_reply_markup(reply_markup=None)
        ids = [b for b, _ in app.names()] if c.data == "rsall" else [int(c.data[4:])]
        closed = [(L.branch_name(b), L.reset(b, c.from_user.id)) for b in ids]
        await app.to_owners(texts.summary(closed, f"🔒 Yopilgan davr hisoboti · {now():%d.%m.%Y %H:%M}")
                            + "\n\n🔄 Hisob nolga tushirildi. Yangi davr boshlandi.")
        for b in ids:
            await app.to_branch(b, "🔄 Rahbar hisobni qayta boshladi. Yangi davr boshlandi, hisob 0 dan.")
        await c.answer("Qayta boshlandi")

    @r.message()
    async def fallback(m: Message):
        await m.answer("Quyidagi tugmalardan birini tanlang 👇", reply_markup=OWNER_MENU)

    return r


# =====================================================================
#                         ESLATMA (har kuni)
# =====================================================================
async def reminder_loop(app: App):
    sent_on = None
    while True:
        n = now()
        if app.reminder and n.strftime("%H:%M") >= app.reminder and sent_on != n.date():
            sent_on = n.date()
            day = n.strftime("%Y-%m-%d")
            missing = [(b, nm) for b, nm in app.names() if app.ledger.day_totals(b, day).hisobotlar == 0]
            for b, _ in missing:
                old = app.ledger.missing_days(b, day)
                extra = ("\nOldingi topshirilmagan kunlar: " + ", ".join(dmy(x)[:5] for x in old)) if old else ""
                await app.to_branch(b, f"⏰ Soat {app.reminder} bo'ldi, bugungi hisobot hali topshirilmadi! «{B_REPORT}» tugmasini bosib, hozir kiriting.{extra}")
            if missing:
                await app.to_owners(f"⏰ Soat {app.reminder} · bugun hisobot topshirmagan filiallar:\n" + "\n".join(f"• {escape(nm)}" for _, nm in missing))
        await asyncio.sleep(30)


# =====================================================================
def build(config: dict, session=None) -> tuple[App, Dispatcher, list[Bot]]:
    props = DefaultBotProperties(parse_mode="HTML")
    mk = lambda token: Bot(token, default=props, session=session)
    ledger = Ledger(config.get("db_path", "hisob.db"))
    ids = ledger.sync_branches([b["name"] for b in config["branches"]])
    app = App(ledger=ledger, owner_bot=mk(config["owner_bot_token"]), owner_pin=str(config["owner_pin"]),
              reminder=config.get("eslatma_soati"))
    for b in config["branches"]:
        bid = ids[b["name"]]
        app.order.append(bid)
        token = b.get("bot_token") or config["filial_bot_token"]   # odatda hamma filialga bitta bot
        bot = next((x for x in app.branch_bots.values() if x.token == token), None) or mk(token)
        app.branch_bots[bot.id] = bot
        pins = app.bot_branches.setdefault(bot.id, {})
        if str(b["pin"]) in pins:
            raise ValueError(f"Parol takrorlangan: {b['name']} (har bir filialning paroli har xil bo'lsin)")
        pins[str(b["pin"])] = bid
    if app.owner_bot.id in app.branch_bots:
        raise ValueError("Rahbar boti va filial boti bir xil bo'lmasin")
    dp = Dispatcher()
    dp["app"] = app
    dp.include_router(owner_router(app))
    dp.include_router(branch_router(app))
    return app, dp, [app.owner_bot, *app.branch_bots.values()]


async def main(path: str = "config.json"):
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    with open(path, encoding="utf-8") as f:
        config = json.load(f)
    app, dp, bots = build(config)
    asyncio.create_task(reminder_loop(app))
    log.info("Ishga tushdi: rahbar boti + %d filial boti", len(app.branch_bots))
    await dp.start_polling(*bots)
