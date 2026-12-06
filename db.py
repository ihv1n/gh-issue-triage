import sqlite3
import json
from typing import List, Dict, Optional


class TriageDB:
    """SQLite database storing triage history."""

    def __init__(self, db_path: str = "triage.db"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS triage_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                issue_number INTEGER NOT NULL,
                title TEXT NOT NULL,
                issue_type TEXT NOT NULL DEFAULT 'unknown',
                priority TEXT NOT NULL DEFAULT 'medium',
                summary TEXT NOT NULL DEFAULT '',
                labels TEXT NOT NULL DEFAULT '[]',
                triaged_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        self.conn.commit()

    def store_triage(
        self,
        issue_number: int,
        title: str,
        issue_type: str,
        priority: str,
        summary: str,
        labels: List[str],
    ) -> None:
        """Store a triage decision."""
        self.conn.execute(
            """INSERT INTO triage_history
               (issue_number, title, issue_type, priority, summary, labels)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (issue_number, title, issue_type, priority, summary, json.dumps(labels)),
        )
        self.conn.commit()

    def get_triage_history(
        self, issue_number: Optional[int] = None
    ) -> List[Dict]:
        """Retrieve triage history, optionally filtered by issue number."""
        query = "SELECT issue_number, title, issue_type, priority, summary, labels, triaged_at FROM triage_history"
        params: List = []
        if issue_number is not None:
            query += " WHERE issue_number = ?"
            params.append(issue_number)
        query += " ORDER BY triaged_at DESC"
        cursor = self.conn.execute(query, params)
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def close(self) -> None:
        self.conn.close()

    def reset(self) -> None:
        """Reset the database (delete all rows)."""
        self.conn.execute("DELETE FROM triage_history")
        self.conn.commit()
