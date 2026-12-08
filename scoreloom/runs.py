import json
import os
import sqlite3
import threading
import time


def load_cases(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


class RunLog:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS runs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at REAL NOT NULL,
                passed INTEGER NOT NULL,
                failed INTEGER NOT NULL,
                payload TEXT NOT NULL
            )
            """
        )
        self.conn.commit()

    def add(self, summary):
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO runs (created_at, passed, failed, payload) VALUES (?, ?, ?, ?)",
                    (time.time(), summary["passed"], summary["failed"], json.dumps(summary)),
                )

    def latest(self):
        with self._lock:
            row = self.conn.execute(
                "SELECT payload FROM runs ORDER BY id DESC LIMIT 1"
            ).fetchone()
        if not row:
            return None
        return json.loads(row[0])

    def close(self):
        self.conn.close()
