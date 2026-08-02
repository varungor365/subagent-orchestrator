from __future__ import annotations

import json
import sqlite3
from typing import Any


class SharedMemory:
    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self._conn = None
        if db_path == ":memory:":
            # Keep a persistent connection for in-memory DBs
            self._conn = sqlite3.connect(":memory:", check_same_thread=False)
        self._init_db()
        
    def _get_connection(self):
        if self._conn:
            return self._conn
        return sqlite3.connect(self.db_path)
        
    def _init_db(self):
        with self._get_connection() as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS messages (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    agent_name TEXT,
                    role TEXT,
                    content TEXT,
                    metadata TEXT,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.execute('''
                CREATE TABLE IF NOT EXISTS state (
                    key TEXT PRIMARY KEY,
                    value TEXT
                )
            ''')
            
    def add_message(self, agent_name: str, role: str, content: str, metadata: dict[str, Any] | None = None):
        with self._get_connection() as conn:
            conn.execute(
                "INSERT INTO messages (agent_name, role, content, metadata) VALUES (?, ?, ?, ?)",
                (agent_name, role, content, json.dumps(metadata or {}))
            )
            
    def get_messages(self, limit: int = 100) -> list[dict]:
        with self._get_connection() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute(
                "SELECT * FROM messages ORDER BY timestamp DESC LIMIT ?", (limit,)
            ).fetchall()
            
            return [
                {
                    "agent_name": row["agent_name"],
                    "role": row["role"],
                    "content": row["content"],
                    "metadata": json.loads(row["metadata"]),
                    "timestamp": row["timestamp"]
                }
                for row in reversed(rows)
            ]
            
    def set_state(self, key: str, value: Any):
        with self._get_connection() as conn:
            conn.execute(
                "INSERT OR REPLACE INTO state (key, value) VALUES (?, ?)",
                (key, json.dumps(value))
            )
            
    def get_state(self, key: str, default: Any = None) -> Any:
        with self._get_connection() as conn:
            row = conn.execute("SELECT value FROM state WHERE key = ?", (key,)).fetchone()
            if row:
                return json.loads(row[0])
            return default
