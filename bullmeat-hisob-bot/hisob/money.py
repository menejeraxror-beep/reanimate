"""Pul summalarini o'qish va chiroyli yozish."""
import re

_SUFFIX = [("mlrd", 10**9), ("million", 10**6), ("миллион", 10**6), ("mln", 10**6), ("млн", 10**6),
           ("ming", 1000), ("минг", 1000), ("тыс", 1000), ("m", 10**6), ("м", 10**6), ("k", 1000), ("к", 1000)]


def parse_amount(text: str) -> int | None:
    """'1 250 000', '1.250.000', '1,5 mln', '800 ming', '800k', '0' -> int (so'm). Noto'g'ri bo'lsa None."""
    if text is None:
        return None
    t = text.strip().lower()
    t = re.sub(r"(so'?m|sum|сум|сўм|uzs)\.?$", "", t).strip()
    mult = 1
    for w, m in _SUFFIX:
        if t.endswith(w):
            t, mult = t[: -len(w)].strip(), m
            break
    t = t.replace(" ", "").replace(" ", "").replace("'", "")
    if not t:
        return None
    if mult != 1:
        t = t.replace(",", ".")
        if not re.fullmatch(r"\d+(\.\d+)?", t):
            return None
        return int(round(float(t) * mult))
    # oddiy son: nuqta/vergul minglik ajratuvchi
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", t):
        t = t.replace(".", "").replace(",", "")
    if not re.fullmatch(r"\d+", t):
        return None
    return int(t)


def fmt(n: int) -> str:
    """1250000 -> "1 250 000 so'm"."""
    sign = "−" if n < 0 else ""
    return f"{sign}{abs(int(n)):,}".replace(",", " ") + " so'm"
