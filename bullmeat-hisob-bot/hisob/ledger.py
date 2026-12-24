"""Hisob-kitob bazasi (SQLite). Telegramdan mustaqil, shuning uchun alohida test qilinadi."""
import sqlite3
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Tashkent")
KINDS = ("naqd", "terminal", "click", "xarajat", "olindi")


def now() -> datetime:
    return datetime.now(TZ)


def ts() -> str:
    return now().isoformat(timespec="microseconds")


def today() -> str:
    return now().strftime("%Y-%m-%d")


@dataclass
class Totals:
    naqd: int = 0
    terminal: int = 0
    click: int = 0
    xarajat: int = 0
    olindi: int = 0
    hisobotlar: int = 0

    # Eslatma: 'naqd' maydonida filial kiritgan UMUMIY savdo saqlanadi
    # (naqd + terminal + Click hammasi birga). Terminal va Click shu summaning ichida.

    @property
    def savdo(self) -> int:          # umumiy savdo
        return self.naqd

    @property
    def naqd_pul(self) -> int:       # umumiy savdodan naqd pulda tushgani: umumiy − terminal − Click
        return self.naqd - self.terminal - self.click

    @property
    def qoldiq(self) -> int:         # filial qo'lidagi naqd pul: naqd pul − xarajat − rahbar olgan pul
        return self.naqd_pul - self.xarajat - self.olindi

    def __add__(self, o: "Totals") -> "Totals":
        return Totals(*(getattr(self, k) + getattr(o, k) for k in (*KINDS, "hisobotlar")))


class Ledger:
    def __init__(self, path: str):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
        PRAGMA journal_mode=WAL;
        CREATE TABLE IF NOT EXISTS branches(
            id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, reset_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS staff(
            tg_id INTEGER NOT NULL, bot_id INTEGER NOT NULL, branch_id INTEGER NOT NULL, name TEXT,
            PRIMARY KEY(tg_id, bot_id));
        CREATE TABLE IF NOT EXISTS owners(tg_id INTEGER PRIMARY KEY, name TEXT);
        CREATE TABLE IF NOT EXISTS entries(
            id INTEGER PRIMARY KEY, branch_id INTEGER NOT NULL, type TEXT NOT NULL,  -- 'hisobot' | 'olindi'
            naqd INTEGER DEFAULT 0, terminal INTEGER DEFAULT 0, click INTEGER DEFAULT 0,
            xarajat INTEGER DEFAULT 0, olindi INTEGER DEFAULT 0, note TEXT,
            user_id INTEGER, user_name TEXT, created_at TEXT NOT NULL, cancelled INTEGER DEFAULT 0);
        CREATE TABLE IF NOT EXISTS resets(
            id INTEGER PRIMARY KEY, branch_id INTEGER NOT NULL, at TEXT NOT NULL,
            naqd INTEGER, terminal INTEGER, click INTEGER, xarajat INTEGER, olindi INTEGER, by_user INTEGER);
        """)
        # 'kun' — hisobot qaysi kun uchun (kechikib kiritilsa ham o'sha kun). Eski bazaga avtomatik qo'shiladi.
        cols = [r[1] for r in self.db.execute("PRAGMA table_info(entries)")]
        if "kun" not in cols:
            self.db.execute("ALTER TABLE entries ADD COLUMN kun TEXT")
            self.db.execute("UPDATE entries SET kun=substr(created_at,1,10) WHERE kun IS NULL")
            # Eski versiyada 'naqd' faqat naqd savdo edi (terminal va Click alohida).
            # Yangi versiyada 'naqd' = umumiy savdo (hammasi birga). Eski yozuvlarni yangi ko'rinishga o'tkazamiz,
            # aks holda eski kunlarning savdosi kam ko'rinadi.
            self.db.execute("UPDATE entries SET naqd = naqd + terminal + click WHERE type='hisobot'")
            self.db.execute("UPDATE resets SET naqd = naqd + terminal + click")
        self.db.commit()

    # ---------- filiallar ----------
    def sync_branches(self, names: list[str]) -> dict[str, int]:
        stamp = ts()
        for n in names:
            self.db.execute("INSERT OR IGNORE INTO branches(name, reset_at) VALUES(?, ?)", (n, stamp))
        self.db.commit()
        rows = self.db.execute("SELECT id, name FROM branches").fetchall()
        return {r["name"]: r["id"] for r in rows if r["name"] in names}

    def branch_name(self, branch_id: int) -> str:
        return self.db.execute("SELECT name FROM branches WHERE id=?", (branch_id,)).fetchone()["name"]

    def reset_at(self, branch_id: int) -> str:
        return self.db.execute("SELECT reset_at FROM branches WHERE id=?", (branch_id,)).fetchone()["reset_at"]

    # ---------- foydalanuvchilar ----------
    def add_owner(self, tg_id: int, name: str):
        self.db.execute("INSERT OR REPLACE INTO owners VALUES(?, ?)", (tg_id, name))
        self.db.commit()

    def is_owner(self, tg_id: int) -> bool:
        return self.db.execute("SELECT 1 FROM owners WHERE tg_id=?", (tg_id,)).fetchone() is not None

    def owners(self) -> list[int]:
        return [r[0] for r in self.db.execute("SELECT tg_id FROM owners")]

    def add_staff(self, tg_id: int, bot_id: int, branch_id: int, name: str):
        self.db.execute("INSERT OR REPLACE INTO staff VALUES(?, ?, ?, ?)", (tg_id, bot_id, branch_id, name))
        self.db.commit()

    def staff_branch(self, tg_id: int, bot_id: int) -> int | None:
        r = self.db.execute("SELECT branch_id FROM staff WHERE tg_id=? AND bot_id=?", (tg_id, bot_id)).fetchone()
        return r[0] if r else None

    def branch_staff(self, branch_id: int) -> list[tuple[int, int]]:
        """[(tg_id, bot_id), ...] — filial xodimlari (xabar yuborish uchun)."""
        return [(r[0], r[1]) for r in self.db.execute("SELECT tg_id, bot_id FROM staff WHERE branch_id=?", (branch_id,))]

    def branch_staff_full(self, branch_id: int) -> list[tuple[int, int, str]]:
        return [(r[0], r[1], r[2] or str(r[0])) for r in
                self.db.execute("SELECT tg_id, bot_id, name FROM staff WHERE branch_id=?", (branch_id,))]

    def remove_staff(self, tg_id: int, bot_id: int):
        self.db.execute("DELETE FROM staff WHERE tg_id=? AND bot_id=?", (tg_id, bot_id))
        self.db.commit()

    # ---------- yozuvlar ----------
    def add_report(self, branch_id: int, naqd: int, terminal: int, click: int, xarajat: int,
                   note: str | None, user_id: int, user_name: str, kun: str | None = None) -> int:
        cur = self.db.execute(
            "INSERT INTO entries(branch_id, type, naqd, terminal, click, xarajat, note, user_id, user_name, created_at, kun)"
            " VALUES(?, 'hisobot', ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (branch_id, naqd, terminal, click, xarajat, note, user_id, user_name, ts(), kun or today()))
        self.db.commit()
        return cur.lastrowid

    def add_collection(self, branch_id: int, amount: int, note: str | None, user_id: int, user_name: str) -> int:
        cur = self.db.execute(
            "INSERT INTO entries(branch_id, type, olindi, note, user_id, user_name, created_at, kun)"
            " VALUES(?, 'olindi', ?, ?, ?, ?, ?, ?)",
            (branch_id, amount, note, user_id, user_name, ts(), today()))
        self.db.commit()
        return cur.lastrowid

    def totals(self, branch_id: int) -> Totals:
        r = self.db.execute(
            "SELECT COALESCE(SUM(naqd),0), COALESCE(SUM(terminal),0), COALESCE(SUM(click),0),"
            " COALESCE(SUM(xarajat),0), COALESCE(SUM(olindi),0), COALESCE(SUM(type='hisobot'),0)"
            " FROM entries WHERE branch_id=? AND cancelled=0 AND created_at > ?",
            (branch_id, self.reset_at(branch_id))).fetchone()
        return Totals(*r)

    def day_totals(self, branch_id: int, day: str) -> Totals:
        """day = 'YYYY-MM-DD' (Toshkent vaqti)."""
        r = self.db.execute(
            "SELECT COALESCE(SUM(naqd),0), COALESCE(SUM(terminal),0), COALESCE(SUM(click),0),"
            " COALESCE(SUM(xarajat),0), COALESCE(SUM(olindi),0), COALESCE(SUM(type='hisobot'),0)"
            " FROM entries WHERE branch_id=? AND cancelled=0 AND kun=?",
            (branch_id, day)).fetchone()
        return Totals(*r)

    def missing_days(self, branch_id: int, day: str | None = None, window: int = 10) -> list[str]:
        """Hisobot topshirilmagan kunlar (bugundan oldingi, eng ko'pi `window` kun), eskisidan boshlab.
        Filial birinchi hisobotini topshirgan kundan oldingi kunlar hisoblanmaydi."""
        first = self.db.execute("SELECT MIN(kun) FROM entries WHERE branch_id=? AND type='hisobot' AND cancelled=0",
                                (branch_id,)).fetchone()[0]
        if not first:
            return []
        end = date.fromisoformat(day or today())
        d = max(date.fromisoformat(first), end - timedelta(days=window))
        done = {r[0] for r in self.db.execute(
            "SELECT DISTINCT kun FROM entries WHERE branch_id=? AND type='hisobot' AND cancelled=0 AND kun>=?",
            (branch_id, d.isoformat()))}
        out = []
        while d < end:
            if d.isoformat() not in done:
                out.append(d.isoformat())
            d += timedelta(days=1)
        return out

    def recent(self, branch_id: int, limit: int = 10) -> list[sqlite3.Row]:
        return self.db.execute(
            "SELECT * FROM entries WHERE branch_id=? AND cancelled=0 AND created_at > ? ORDER BY id DESC LIMIT ?",
            (branch_id, self.reset_at(branch_id), limit)).fetchall()

    def entry(self, entry_id: int) -> sqlite3.Row | None:
        return self.db.execute("SELECT * FROM entries WHERE id=?", (entry_id,)).fetchone()

    def cancel(self, entry_id: int) -> bool:
        cur = self.db.execute("UPDATE entries SET cancelled=1 WHERE id=? AND cancelled=0", (entry_id,))
        self.db.commit()
        return cur.rowcount == 1

    def reset(self, branch_id: int, by_user: int) -> Totals:
        """Filial hisobini nolga tushiradi. Eski yozuvlar o'chmaydi, arxivda qoladi."""
        t = self.totals(branch_id)
        stamp = ts()
        self.db.execute("INSERT INTO resets(branch_id, at, naqd, terminal, click, xarajat, olindi, by_user)"
                        " VALUES(?, ?, ?, ?, ?, ?, ?, ?)",
                        (branch_id, stamp, t.naqd, t.terminal, t.click, t.xarajat, t.olindi, by_user))
        self.db.execute("UPDATE branches SET reset_at=? WHERE id=?", (stamp, branch_id))
        self.db.commit()
        return t
