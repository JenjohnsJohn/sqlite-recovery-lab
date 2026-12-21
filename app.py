import sqlite3


def migrate(db):
    db.execute("CREATE TABLE notes(id INTEGER PRIMARY KEY, title TEXT NOT NULL)")
    db.execute("INSERT INTO notes VALUES (1,'original')")


def snapshot(db):
    if db.in_transaction:
        raise ValueError("commit or roll back before copying")
    target = sqlite3.connect(":memory:")
    try:
        db.backup(target)
        if target.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise ValueError("integrity check failed")
        if target.execute("PRAGMA foreign_key_check").fetchall():
            raise ValueError("foreign key violations")
        return target
    except Exception:
        target.close()
        raise
