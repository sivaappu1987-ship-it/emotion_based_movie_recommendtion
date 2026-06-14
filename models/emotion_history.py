import sqlite3
from typing import List, Optional, Dict

class EmotionHistory:
    def __init__(self, database_path: str):
        self.database_path = database_path

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def save_detection(self, emotion: str, confidence: float, movie_name: str):
        query = '''INSERT INTO emotion_history (emotion, confidence, movie_name) VALUES (?, ?, ?)'''
        with self._connect() as conn:
            conn.execute(query, (emotion, confidence, movie_name))
            conn.commit()

    def fetch_history(self, emotion_filter: Optional[str] = None, date_filter: Optional[str] = None) -> List[Dict]:
        query = 'SELECT id, emotion, confidence, movie_name, detected_at FROM emotion_history WHERE 1=1'
        params = []
        if emotion_filter:
            query += ' AND emotion = ?'
            params.append(emotion_filter)
        if date_filter:
            query += ' AND DATE(detected_at) = DATE(?)'
            params.append(date_filter)
        query += ' ORDER BY detected_at DESC'
        with self._connect() as conn:
            cursor = conn.execute(query, params)
            rows = cursor.fetchall()
        return [
            {
                'id': row[0],
                'emotion': row[1],
                'confidence': row[2],
                'movie_name': row[3],
                'detected_at': row[4]
            }
            for row in rows
        ]
