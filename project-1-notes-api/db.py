
import os
import sqlite3
from contextlib import closing

# The database file path can be changed with an environment variable.
DB_PATH = os.getenv("NOTES_DB", "notes.db")


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the notes table if it does not exist. Never deletes data."""
    with closing(_connect()) as conn, conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS notes ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "text TEXT NOT NULL)"
        )


def add_note(text):
    with closing(_connect()) as conn, conn:
        cur = conn.execute("INSERT INTO notes (text) VALUES (?)", (text,))
        return {"id": cur.lastrowid, "text": text}


def list_notes():
    with closing(_connect()) as conn:
        rows = conn.execute("SELECT id, text FROM notes ORDER BY id").fetchall()
    return [dict(r) for r in rows]


def get_note(note_id):
    with closing(_connect()) as conn:
        row = conn.execute(
            "SELECT id, text FROM notes WHERE id = ?", (note_id,)
        ).fetchone()
    return dict(row) if row else None


def delete_note(note_id):
    with closing(_connect()) as conn, conn:
        cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        return cur.rowcount > 0