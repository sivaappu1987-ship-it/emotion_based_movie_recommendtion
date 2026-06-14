import requests
from typing import Dict

class OMDbService:
    BASE_URL = 'http://www.omdbapi.com/'

    def __init__(self, api_key: str):
        self.api_key = api_key

    def fetch_movie(self, title: str) -> Dict:
        if not self.api_key:
            return self._fallback_movie(title)
        params = {
            'apikey': self.api_key,
            't': title,
            'plot': 'short'
        }
        try:
            response = requests.get(self.BASE_URL, params=params, timeout=8)
            response.raise_for_status()
            data = response.json()
            if data.get('Response') == 'False':
                return self._fallback_movie(title)
            return {
                'title': data.get('Title', title),
                'year': data.get('Year', 'N/A'),
                'imdb_rating': data.get('imdbRating', 'N/A'),
                'genre': data.get('Genre', 'N/A'),
                'poster': data.get('Poster', 'https://via.placeholder.com/400x600?text=No+Poster'),
                'plot': data.get('Plot', 'Plot not available.'),
                'trailer_url': f"https://www.youtube.com/results?search_query={requests.utils.quote(title + ' trailer')}"
            }
        except Exception:
            return self._fallback_movie(title)

    def _fallback_movie(self, title: str) -> Dict:
        return {
            'title': title,
            'year': 'N/A',
            'imdb_rating': 'N/A',
            'genre': 'Trending',
            'poster': 'https://via.placeholder.com/400x600?text=No+Poster',
            'plot': 'No description available.',
            'trailer_url': f"https://www.youtube.com/results?search_query={requests.utils.quote(title + ' trailer')}"
        }
