import sqlite3
from datetime import datetime, timedelta
from typing import Dict, List

class Analytics:
    def __init__(self, database_path: str):
        self.database_path = database_path

    def _connect(self):
        return sqlite3.connect(self.database_path)

    def get_emotion_distribution(self) -> Dict[str, int]:
        query = '''SELECT emotion, COUNT(*) FROM emotion_history GROUP BY emotion'''
        with self._connect() as conn:
            rows = conn.execute(query).fetchall()
        distribution = {emotion: count for emotion, count in rows}
        return distribution

    def get_total_detections(self) -> int:
        query = 'SELECT COUNT(*) FROM emotion_history'
        with self._connect() as conn:
            total = conn.execute(query).fetchone()[0]
        return total

    def get_weekly_trend(self) -> Dict[str, List]:
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=6)
        date_labels = [(start_date + timedelta(days=i)).isoformat() for i in range(7)]
        emotions = ['happy', 'sad', 'angry', 'fear', 'surprise', 'neutral']
        trend = {emotion: [0] * 7 for emotion in emotions}
        query = '''SELECT DATE(detected_at), emotion, COUNT(*)
                   FROM emotion_history
                   WHERE DATE(detected_at) BETWEEN ? AND ?
                   GROUP BY DATE(detected_at), emotion'''
        with self._connect() as conn:
            rows = conn.execute(query, (start_date.isoformat(), end_date.isoformat())).fetchall()
        for record_date, emotion, count in rows:
            if record_date in date_labels and emotion in trend:
                trend[emotion][date_labels.index(record_date)] = count
        return {'labels': date_labels, 'series': trend}
