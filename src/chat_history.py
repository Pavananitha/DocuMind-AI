
import sqlite3
import json
import uuid

from datetime import datetime
from pathlib import Path


# Always create database in project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DB_PATH = PROJECT_ROOT / "chat_history.db"


def get_connection():

    conn = sqlite3.connect(DB_PATH)

    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")

    return conn


def initialize_database():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (

                id TEXT PRIMARY KEY,

                title TEXT NOT NULL,

                created_at TEXT NOT NULL,

                updated_at TEXT NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                conversation_id TEXT NOT NULL,

                role TEXT NOT NULL,

                content TEXT NOT NULL,

                sources TEXT,

                created_at TEXT NOT NULL,

                FOREIGN KEY(conversation_id)
                REFERENCES conversations(id)
                ON DELETE CASCADE
            )
        """)


def create_conversation(title="New Chat"):

    conversation_id = str(uuid.uuid4())

    now = datetime.now().isoformat()

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO conversations
            (id, title, created_at, updated_at)

            VALUES (?, ?, ?, ?)
        """, (
            conversation_id,
            title,
            now,
            now
        ))

    return conversation_id


def get_conversations():

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT *

            FROM conversations

            ORDER BY updated_at DESC
        """).fetchall()

        return [dict(row) for row in rows]


def update_conversation_title(
    conversation_id,
    title
):

    with get_connection() as conn:

        conn.execute("""
            UPDATE conversations

            SET title = ?, updated_at = ?

            WHERE id = ?
        """, (
            title,
            datetime.now().isoformat(),
            conversation_id
        ))


def save_message(
    conversation_id,
    role,
    content,
    sources=None
):

    now = datetime.now().isoformat()

    sources_json = json.dumps(sources or [])

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO messages
            (
                conversation_id,
                role,
                content,
                sources,
                created_at
            )

            VALUES (?, ?, ?, ?, ?)
        """, (
            conversation_id,
            role,
            content,
            sources_json,
            now
        ))

        conn.execute("""
            UPDATE conversations

            SET updated_at = ?

            WHERE id = ?
        """, (
            now,
            conversation_id
        ))


def get_messages(conversation_id):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT *

            FROM messages

            WHERE conversation_id = ?

            ORDER BY id ASC
        """, (conversation_id,)).fetchall()

        messages = []

        for row in rows:

            message = dict(row)

            message["sources"] = json.loads(
                message["sources"] or "[]"
            )

            messages.append(message)

        return messages


def delete_conversation(conversation_id):

    with get_connection() as conn:

        conn.execute("""
            DELETE FROM conversations

            WHERE id = ?
        """, (conversation_id,))
