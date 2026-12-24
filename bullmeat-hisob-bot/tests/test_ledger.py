from hisob.ledger import Ledger
from hisob.money import fmt, parse_amount


def test_parse():
    assert parse_amount("2 500 000") == 2_500_000
    assert parse_amount("2.500.000") == 2_500_000
    assert parse_amount("2,5 mln") == 2_500_000
    assert parse_amount("800 ming") == 800_000
    assert parse_amount("800k") == 800_000
    assert parse_amount("1250000 so'm") == 1_250_000
    assert parse_amount("0") == 0
    assert parse_amount("abc") is None and parse_amount("") is None and parse_amount("-5") is None
    assert fmt(1250000) == "1 250 000 so'm" and fmt(-5000) == "−5 000 so'm"


def test_flow(tmp_path):
    L = Ledger(str(tmp_path / "h.db"))
    ids = L.sync_branches(["Chorsu", "Markaz"])
    a, b = ids["Chorsu"], ids["Markaz"]
    L.add_report(a, 4_500_000, 1_000_000, 500_000, 200_000, "gaz", 1, "x")  # umumiy savdo 4,5 mln
    L.add_report(a, 2_000_000, 0, 0, 100_000, None, 1, "x")      # ertangi kun: eskisiga qo'shiladi
    t = L.totals(a)
    assert (t.savdo, t.naqd_pul, t.xarajat, t.qoldiq) == (6_500_000, 5_000_000, 300_000, 4_700_000)
    L.add_collection(a, 4_000_000, None, 9, "boss")                # rahbar oldi -> qoldiqdan ayiriladi
    assert L.totals(a).qoldiq == 700_000
    eid = L.add_report(b, 1_000_000, 0, 0, 0, None, 2, "y")
    assert L.cancel(eid) and not L.cancel(eid) and L.totals(b).naqd == 0
    closed = L.reset(a, 9)                                         # qayta boshlash
    assert closed.qoldiq == 700_000 and L.totals(a).savdo == 0 and L.totals(a).qoldiq == 0
    L.add_report(a, 100, 0, 0, 0, None, 1, "x")
    assert L.totals(a).naqd == 100
    assert L.sync_branches(["Chorsu", "Markaz"]) == ids          # qayta ishga tushganda id o'zgarmaydi


def test_missing_days_and_migration(tmp_path):
    import sqlite3
    from datetime import date, timedelta
    from hisob.ledger import today
    p = str(tmp_path / "old.db")
    L = Ledger(p)
    a = L.sync_branches(["Chorsu"])["Chorsu"]
    T = date.fromisoformat(today())
    d = lambda n: (T - timedelta(days=n)).isoformat()
    assert L.missing_days(a) == []                                  # hali hisobot yo'q -> qarz yo'q
    L.add_report(a, 100, 0, 0, 0, None, 1, "x", kun=d(4))
    L.add_report(a, 100, 0, 0, 0, None, 1, "x", kun=d(2))
    assert L.missing_days(a) == [d(3), d(1)]                        # 3 kun oldin va kecha topshirilmagan
    L.add_report(a, 500, 0, 0, 0, None, 1, "x", kun=d(1))           # kechagisini bugun kiritdi
    assert L.missing_days(a) == [d(3)]
    assert L.day_totals(a, d(1)).naqd == 500 and L.day_totals(a, today()).hisobotlar == 0
    # eski baza ('kun' ustunisiz) ochilganda ustun qo'shiladi va to'ldiriladi
    db = sqlite3.connect(str(tmp_path / "legacy.db"))
    db.executescript("CREATE TABLE entries(id INTEGER PRIMARY KEY, branch_id INTEGER NOT NULL, type TEXT NOT NULL,"
                     " naqd INTEGER DEFAULT 0, terminal INTEGER DEFAULT 0, click INTEGER DEFAULT 0, xarajat INTEGER DEFAULT 0,"
                     " olindi INTEGER DEFAULT 0, note TEXT, user_id INTEGER, user_name TEXT, created_at TEXT NOT NULL,"
                     " cancelled INTEGER DEFAULT 0);"
                     "INSERT INTO entries(branch_id, type, naqd, created_at) VALUES(1, 'hisobot', 7, '2026-12-10T21:00:00+05:00');")
    db.commit(); db.close()
    L2 = Ledger(str(tmp_path / "legacy.db"))
    assert L2.day_totals(1, "2026-12-10").naqd == 7


def test_old_reports_keep_their_totals(tmp_path):
    """Eski versiyada naqd/terminal/Click alohida kiritilgan. Yangilangandan keyin ham jami savdo o'zgarmasligi kerak."""
    import sqlite3
    p = str(tmp_path / "v1.db")
    db = sqlite3.connect(p)
    db.executescript("CREATE TABLE entries(id INTEGER PRIMARY KEY, branch_id INTEGER NOT NULL, type TEXT NOT NULL,"
                     " naqd INTEGER DEFAULT 0, terminal INTEGER DEFAULT 0, click INTEGER DEFAULT 0, xarajat INTEGER DEFAULT 0,"
                     " olindi INTEGER DEFAULT 0, note TEXT, user_id INTEGER, user_name TEXT, created_at TEXT NOT NULL,"
                     " cancelled INTEGER DEFAULT 0);"
                     "CREATE TABLE branches(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL, reset_at TEXT NOT NULL);"
                     "INSERT INTO branches VALUES(1, 'Chorsu', '2026-12-01T00:00:00+05:00');"
                     "INSERT INTO entries(branch_id, type, naqd, terminal, click, xarajat, created_at)"
                     " VALUES(1, 'hisobot', 1000000, 500000, 200000, 100000, '2026-12-10T21:00:00+05:00');"
                     "INSERT INTO entries(branch_id, type, olindi, created_at) VALUES(1, 'olindi', 300000, '2026-12-11T10:00:00+05:00');")
    db.commit(); db.close()
    for _ in range(2):                       # ikki marta ochilsa ham ikki marta qo'shilmasin
        L = Ledger(p)
        t = L.totals(1)
        assert t.savdo == 1_700_000          # eski versiyadagi jami savdo saqlandi
        assert t.naqd_pul == 1_000_000       # naqd savdo o'zgarmadi
        assert t.qoldiq == 1_000_000 - 100_000 - 300_000
        L.db.close()
