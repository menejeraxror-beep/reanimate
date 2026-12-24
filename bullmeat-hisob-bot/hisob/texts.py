"""Xabar matnlari (o'zbekcha, lotin)."""
from datetime import datetime
from html import escape as _escape


def escape(s) -> str:
    return _escape(str(s), quote=False)

from .ledger import TZ, Totals
from .money import fmt


def when(iso: str) -> str:
    return datetime.fromisoformat(iso).astimezone(TZ).strftime("%d.%m.%Y %H:%M")


def card(name: str, t: Totals, since: str | None = None) -> str:
    lines = [
        f"🏪 <b>{escape(name)}</b>",
        f"🧾 <b>Umumiy savdo: {fmt(t.savdo)}</b>",
        f"    💳 shundan terminal: {fmt(t.terminal)}",
        f"    📱 shundan Click / online: {fmt(t.click)}",
        f"    💵 shundan naqd: {fmt(t.naqd_pul)}",
        f"➖ Xarajat: {fmt(t.xarajat)}",
        f"✅ Rahbar olgan: {fmt(t.olindi)}",
        f"💰 <b>Filialdagi naqd qoldiq: {fmt(t.qoldiq)}</b>",
    ]
    if since:
        lines.append(f"<i>Hisob {when(since)} dan beri · hisobotlar: {t.hisobotlar}</i>")
    return "\n".join(lines)


def summary(rows: list[tuple[str, Totals]], title: str = "📊 Umumiy hisob") -> str:
    total = sum((t for _, t in rows), Totals())
    out = [f"<b>{title}</b>", ""]
    for name, t in rows:
        out.append(f"🏪 <b>{escape(name)}</b>\n   savdo {fmt(t.savdo)} · qoldiq {fmt(t.qoldiq)}")
    out += ["", "━━━━━━━━━━━━", "<b>JAMI (barcha filiallar)</b>",
            f"🧾 <b>Umumiy savdo: {fmt(total.savdo)}</b>",
            f"    💳 shundan terminal: {fmt(total.terminal)}",
            f"    📱 shundan Click / online: {fmt(total.click)}",
            f"    💵 shundan naqd: {fmt(total.naqd_pul)}",
            f"➖ Xarajat: {fmt(total.xarajat)}",
            f"✅ Siz olgan: {fmt(total.olindi)}",
            f"💰 <b>Filiallardagi jami naqd: {fmt(total.qoldiq)}</b>"]
    return "\n".join(out)


def report_preview(d: dict) -> str:
    s = f"<b>Hisobotni tekshiring:</b>\n"
    if d.get("kun"):
        y, mo, dd = d["kun"].split("-")
        s += f"📅 Sana: <b>{dd}.{mo}.{y}</b>\n"
    s += (f"🧾 Umumiy savdo: {fmt(d['naqd'])}\n"
         f"    💳 shundan terminal: {fmt(d['terminal'])}\n"
         f"    📱 shundan Click / online: {fmt(d['click'])}\n"
         f"    💵 shundan naqd: {fmt(d['naqd'] - d['terminal'] - d['click'])}\n"
         f"➖ Xarajat: {fmt(d['xarajat'])}")
    if d.get("note"):
        s += f"\n📝 Izoh: {escape(d['note'])}"
    return s


def entry_line(e) -> str:
    if e["type"] == "olindi":
        s = f"#{e['id']} · {when(e['created_at'])} · ✅ rahbar oldi {fmt(e['olindi'])}"
    else:
        s = (f"#{e['id']} · {when(e['created_at'])} · savdo {fmt(e['naqd'])} (terminal {fmt(e['terminal'])}, "
             f"click {fmt(e['click'])}), xarajat {fmt(e['xarajat'])}")
        kun = e["kun"] if "kun" in e.keys() else None
        if kun and kun != e["created_at"][:10]:
            s += f" · 📅 {kun[8:10]}.{kun[5:7]} kun uchun"
    if e["note"]:
        s += f" ({escape(e['note'])})"
    return s
