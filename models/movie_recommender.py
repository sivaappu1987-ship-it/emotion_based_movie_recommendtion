from typing import List, Dict

EMOTION_TITLE_MAP = {
    'happy': [
        'The Grand Budapest Hotel',
        'Paddington 2',
        'Crazy Rich Asians',
        'School of Rock',
        'La La Land'
    ],
    'sad': [
        'The Pursuit of Happyness',
        'The Intouchables',
        'A Beautiful Mind',
        'Good Will Hunting',
        'Silver Linings Playbook'
    ],
    'angry': [
        'Inside Out',
        'Mrs. Doubtfire',
        'The Mask',
        'Guardians of the Galaxy',
        'Big Fish'
    ],
    'fear': [
        'The Martian',
        'Limitless',
        'The Truman Show',
        'The Pursuit of Happyness',
        'Hidden Figures'
    ],
    'surprise': [
        'Knives Out',
        'Inception',
        'Sixth Sense',
        'Shutter Island',
        'The Prestige'
    ],
    'neutral': [
        'Top Gun: Maverick',
        'Inception',
        'Parasite',
        'Spider-Man: Into the Spider-Verse',
        'Knives Out'
    ]
}

class MovieRecommender:
    def __init__(self):
        self.emotion_title_map = EMOTION_TITLE_MAP

    def get_titles(self, emotion: str) -> List[str]:
        return self.emotion_title_map.get(emotion, self.emotion_title_map['neutral'])

    def get_genres(self, emotion: str) -> List[str]:
        genre_map = {
            'happy': ['Comedy', 'Adventure'],
            'sad': ['Feel-Good', 'Inspirational'],
            'angry': ['Comedy', 'Family'],
            'fear': ['Motivational', 'Drama'],
            'surprise': ['Mystery', 'Thriller'],
            'neutral': ['Trending']
        }
        return genre_map.get(emotion, genre_map['neutral'])

    def recommend(self, emotion: str) -> List[Dict]:
        titles = self.get_titles(emotion)
        genres = self.get_genres(emotion)
        return [{'title': title, 'tags': genres} for title in titles]
