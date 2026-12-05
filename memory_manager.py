"""
Nihan AI - Long-Term Memory & Continuous Background Preference Monitoring
Uses SQLite to persist user preferences, Mind & Notes entries,
conversation history, and system settings (Monitoring toggle & Auto Cloud Update).
"""

import os
import re
import sqlite3
from datetime import datetime
from typing import Any, Dict, List, Optional


DB_PATH = os.getenv("NIHAN_DB_PATH", "nihan_memory.db")


class MemoryManager:
    def __init__(self, db_path: str = DB_PATH) -> None:
        self.db_path = db_path
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS settings (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS preferences (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    preference_text TEXT NOT NULL UNIQUE,
                    source TEXT DEFAULT 'background_monitor',
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS mind_notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    mood TEXT DEFAULT 'neutral',
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    role TEXT NOT NULL,
                    message TEXT NOT NULL,
                    emotion TEXT DEFAULT 'neutral',
                    created_at TEXT NOT NULL
                );
                """
            )
            defaults = {
                "monitoring_enabled": "true",
                "auto_cloud_update": "true",
                "preferred_language": "hi",
                "voice_profile_id": "nihan_warm_female",
                "cloud_model_version": "gemini-2.5-flash-auto",
                "verification_token": "",
                "last_cloud_sync": datetime.now().isoformat(),
            }
            now = datetime.now().isoformat()
            for k, v in defaults.items():
                conn.execute(
                    "INSERT OR IGNORE INTO settings (key, value, updated_at) VALUES (?, ?, ?)",
                    (k, v, now),
                )

    def get_settings(self) -> Dict[str, Any]:
        with self._connect() as conn:
            rows = conn.execute("SELECT key, value FROM settings").fetchall()
        raw = {r["key"]: r["value"] for r in rows}
        return {
            "monitoring_enabled": raw.get("monitoring_enabled", "true") == "true",
            "auto_cloud_update": raw.get("auto_cloud_update", "true") == "true",
            "preferred_language": raw.get("preferred_language", "hi"),
            "voice_profile_id": raw.get("voice_profile_id", "nihan_warm_female"),
            "cloud_model_version": raw.get("cloud_model_version", "gemini-2.5-flash-auto"),
            "verification_token": raw.get("verification_token", ""),
            "last_cloud_sync": raw.get("last_cloud_sync", ""),
        }

    def update_setting(self, key: str, value: str) -> None:
        now = datetime.now().isoformat()
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO settings (key, value, updated_at)
                VALUES (?, ?, ?)
                ON CONFLICT(key) DO UPDATE SET value = excluded.value, updated_at = excluded.updated_at
                """,
                (key, value, now),
            )

    def log_message(self, role: str, message: str, emotion: str = "neutral") -> None:
        now = datetime.now().isoformat()
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO conversations (role, message, emotion, created_at) VALUES (?, ?, ?, ?)",
                (role, message, emotion, now),
            )

    def get_recent_messages(self, limit: int = 20) -> List[Dict[str, str]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT role, message, emotion, created_at FROM conversations ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in reversed(rows)]

    def add_mind_note(self, title: str, content: str, mood: str = "neutral") -> int:
        now = datetime.now().isoformat()
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO mind_notes (title, content, mood, created_at) VALUES (?, ?, ?, ?)",
                (title, content, mood, now),
            )
            return int(cur.lastrowid)

    def get_mind_notes(self, limit: int = 30) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, title, content, mood, created_at FROM mind_notes ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def get_preferences(self) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, category, preference_text, source, created_at FROM preferences ORDER BY id DESC"
            ).fetchall()
        return [dict(r) for r in rows]

    def background_extract_and_save(self, user_text: str, detected_emotion: str) -> Optional[str]:
        """
        Continuous Background Preference Monitoring:
        Extracts user likes, habits, goals, or calming preferences when monitoring is ON.
        """
        settings = self.get_settings()
        if not settings["monitoring_enabled"]:
            return None

        patterns = [
            (r"(?:i like|i love|my favorite|मुझे .* पसंद|पसंद है|আমার .* পছন্দ|ভালো লাগে)\s*(.+)", "personal_like"),
            (r"(?:i want to|my goal is|मेरा लक्ष्य|मैं चाहता हूँ|मैं चाहती हूँ|আমার লক্ষ্য)\s*(.+)", "goal"),
            (r"(?:helps me relax|calms me|मुझे शांत|आराम मिलता)\s*(.+)", "coping_preference"),
        ]

        captured: Optional[str] = None
        for pattern, category in patterns:
            match = re.search(pattern, user_text, flags=re.IGNORECASE)
            if match:
                snippet = user_text.strip()[:140]
                now = datetime.now().isoformat()
                try:
                    with self._connect() as conn:
                        conn.execute(
                            "INSERT OR IGNORE INTO preferences (category, preference_text, source, created_at) VALUES (?, ?, ?, ?)",
                            (category, snippet, "background_monitor", now),
                        )
                    captured = snippet
                except sqlite3.Error:
                    pass
                break

        # Also log emotional milestones into Mind & Notes automatically when strong emotion is detected
        if detected_emotion in {"anxiety_stress", "sadness_loneliness", "joy_gratitude"}:
            self.add_mind_note(
                title=f"Auto-Note ({detected_emotion.replace('_', ' ').title()})",
                content=user_text[:200],
                mood=detected_emotion,
            )

        return captured
