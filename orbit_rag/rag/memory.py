"""Conversation memory backed by SQLite."""

from __future__ import annotations

import sqlite3
import os
import json
from datetime import datetime
from pathlib import Path


class ConversationMemory:
    """Persistent conversation history stored in local SQLite."""

    def __init__(self, db_path: str | None = None):
        if db_path is None:
            db_path = str(Path.home() / ".orbit-rag" / "conversations.db")
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self._conn = sqlite3.connect(db_path, check_same_thread=False)
        self._init_db()

    def _init_db(self):
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS conversations (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id  TEXT NOT NULL,
                question    TEXT NOT NULL,
                answer      TEXT NOT NULL,
                sources     TEXT DEFAULT '[]',
                created_at  TEXT NOT NULL DEFAULT (datetime('now'))
            )
            """
        )
        self._conn.execute(
            """
            CREATE INDEX IF NOT EXISTS idx_conversations_session
            ON conversations(session_id)
            """
        )
        self._conn.commit()

    def add_entry(
        self,
        session_id: str,
        question: str,
        answer: str,
        sources: list[dict] | None = None,
    ):
        self._conn.execute(
            "INSERT INTO conversations (session_id, question, answer, sources) "
            "VALUES (?, ?, ?, ?)",
            (session_id, question, answer, json.dumps(sources or [])),
        )
        self._conn.commit()

    def get_history(
        self, session_id: str, limit: int = 50
    ) -> list[dict]:
        rows = self._conn.execute(
            "SELECT question, answer, sources, created_at "
            "FROM conversations WHERE session_id = ? "
            "ORDER BY id DESC LIMIT ?",
            (session_id, limit),
        ).fetchall()
        result = []
        for row in reversed(rows):
            result.append({
                "question": row[0],
                "answer": row[1],
                "sources": json.loads(row[2]),
                "timestamp": row[3],
            })
        return result

    def clear(self, session_id: str):
        self._conn.execute(
            "DELETE FROM conversations WHERE session_id = ?",
            (session_id,),
        )
        self._conn.commit()

    def close(self):
        self._conn.close()
