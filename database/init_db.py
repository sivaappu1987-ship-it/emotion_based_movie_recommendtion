import sqlite3
from pathlib import Path

CREATE_TABLE_SQL = '''
CREATE TABLE IF NOT EXISTS emotion_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    emotion TEXT NOT NULL,
    confidence REAL NOT NULL,
    movie_name TEXT NOT NULL,
    detected_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
'''

def initialize_database(database_path: str):
    db_path = Path(database_path)
    db_path.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(str(db_path)) as conn:
        conn.executescript(CREATE_TABLE_SQL)
        conn.commit()
