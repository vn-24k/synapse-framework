import sqlite3
import json
import os
from datetime import datetime
from core.logger import get_logger

log = get_logger("VECTOR_MEMORY")

class VectorMemory:
    def __init__(self, db_path="storage/memory/synapse_memory.db"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self._create_table()
        log.info("Memória Vetorial inicializada com SQLite.")

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS memory_chunks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                agent_name TEXT,
                content TEXT,
                metadata TEXT,
                timestamp DATETIME
            )
        """)
        self.conn.commit()

    def store(self, agent_name, content, metadata=None):
        cursor = self.conn.cursor()
        metadata_json = json.dumps(metadata) if metadata else "{}"
        cursor.execute(
            "INSERT INTO memory_chunks (agent_name, content, metadata, timestamp) VALUES (?, ?, ?, ?)",
            (agent_name, content, metadata_json, datetime.now())
        )
        self.conn.commit()
        log.debug(f"Memória armazenada para o agente: {agent_name}")

    def retrieve_recent(self, limit=5):
        cursor = self.conn.cursor()
        cursor.execute("SELECT agent_name, content FROM memory_chunks ORDER BY timestamp DESC LIMIT ?", (limit,))
        return cursor.fetchall()

memory = VectorMemory()
