import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = str(BASE_DIR / 'database' / 'moodflix.db')
OMDB_API_KEY = os.environ.get('OMDB_API_KEY', '')

class Config:
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY', 'moodflix-secret-key')
    DATABASE_PATH = DATABASE_PATH
    OMDB_API_KEY = "279cb584"
    SESSION_COOKIE_SECURE = False
