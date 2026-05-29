"""Simple SQLite storage wrapper.

Provides ``init_db(path)`` to create tables (if not exist) and ``save_article``
to persist generated content.
"""

import sqlite3
from typing import Dict

DB_SCHEMA = """
CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    url TEXT,
    published TEXT,
    content TEXT,
    generated_at TEXT
);
"""


def init_db(db_path: str = "insta_agent.db") -> sqlite3.Connection:
    """Initialize (or connect to) the SQLite database and ensure schema exists."""
    conn = sqlite3.connect(db_path)
    conn.executescript(DB_SCHEMA)
    conn.commit()
    return conn


def save_article(conn: sqlite3.Connection, article: Dict[str, str]) -> None:
    """Insert a generated article record into the DB.

    ``article`` should contain ``title``, ``url``, ``published`` and ``content``.
    """
    sql = """
    INSERT INTO articles (title, url, published, content, generated_at)
    VALUES (?, ?, ?, ?, datetime('now'))
    """
    conn.execute(sql, (
        article.get("title"),
        article.get("url"),
        article.get("published"),
        article.get("content"),
    ))
    conn.commit()
