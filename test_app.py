import unittest
import app


class Tests(unittest.TestCase):
    def test_restore(self):
        import sqlite3
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        app.migrate(db)
        with self.assertRaises(ValueError):
            app.snapshot(db)
        db.commit()
        saved = app.snapshot(db)
        self.addCleanup(saved.close)
        db.execute("UPDATE notes SET title='changed'")
        db.rollback()
        with db:
            db.execute("DELETE FROM notes")
        restored = app.snapshot(saved)
        self.addCleanup(restored.close)
        self.assertEqual(restored.execute("SELECT * FROM notes").fetchall(), [(1, "original")])
        self.assertEqual(db.execute("SELECT count(*) FROM notes").fetchone()[0], 0)
