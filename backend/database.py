import os
import sqlite3
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
DB_PATH = os.getenv("DATABASE_PATH", "discord_intelligence.sqlite3")


def connect() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize() -> None:
    parent = Path(DB_PATH).parent
    if str(parent) not in ("", "."):
        parent.mkdir(parents=True, exist_ok=True)
    with connect() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                message_id TEXT PRIMARY KEY,
                guild_id TEXT NOT NULL,
                channel_id TEXT NOT NULL,
                channel_name TEXT NOT NULL,
                created_at TEXT NOT NULL,
                content TEXT NOT NULL,
                jump_url TEXT NOT NULL,
                edited_at TEXT
            )
        """)
        db.execute("CREATE INDEX IF NOT EXISTS idx_messages_guild ON messages(guild_id)")
        db.execute("CREATE INDEX IF NOT EXISTS idx_messages_channel ON messages(channel_id)")


def save_message(message) -> None:
    if not message.guild or not message.content.strip():
        return
    with connect() as db:
        db.execute("""
            INSERT INTO messages (message_id, guild_id, channel_id, channel_name, created_at, content, jump_url)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(message_id) DO UPDATE SET
                content=excluded.content,
                channel_name=excluded.channel_name,
                edited_at=CURRENT_TIMESTAMP
        """, (
            str(message.id), str(message.guild.id), str(message.channel.id),
            getattr(message.channel, "name", "unknown"), message.created_at.isoformat(),
            message.content, message.jump_url
        ))


def delete_message(message_id: int) -> None:
    with connect() as db:
        db.execute("DELETE FROM messages WHERE message_id = ?", (str(message_id),))
