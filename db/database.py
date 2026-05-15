import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "users.db")


def get_conn():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id       INTEGER PRIMARY KEY,
            full_name     TEXT,
            username      TEXT,
            daromad       TEXT,
            vaqt          TEXT,
            maqsad        TEXT,
            tolov_holati  TEXT DEFAULT 'yoq',
            joined_at     TEXT DEFAULT (datetime('now'))
        )
    """)
    conn.commit()
    conn.close()


def add_user(user_id: int, full_name: str, username: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        INSERT OR IGNORE INTO users (user_id, full_name, username)
        VALUES (?, ?, ?)
    """, (user_id, full_name, username))
    conn.commit()
    conn.close()


def save_answer(user_id: int, column: str, value: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(f"""
        UPDATE users SET {column} = ? WHERE user_id = ?
    """, (value, user_id))
    conn.commit()
    conn.close()


def get_user(user_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    row = cur.fetchone()
    conn.close()
    return row


def set_tolov(user_id: int, holat: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        UPDATE users SET tolov_holati = ? WHERE user_id = ?
    """, (holat, user_id))
    conn.commit()
    conn.close()


def get_all_users():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT user_id FROM users")
    rows = cur.fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_pending_users():
    """To'lov kutilayotgan userlar"""
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT user_id FROM users
        WHERE tolov_holati = 'kutilmoqda'
    """)
    rows = cur.fetchall()
    conn.close()
    return [r[0] for r in rows]


def get_stats():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    total = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM users WHERE date(joined_at) = date('now')")
    today = cur.fetchone()[0]
    cur.execute("SELECT COUNT(*) FROM users WHERE tolov_holati = 'tasdiqlandi'")
    sotilgan = cur.fetchone()[0]
    conn.close()
    return {"total": total, "today": today, "sotilgan": sotilgan}