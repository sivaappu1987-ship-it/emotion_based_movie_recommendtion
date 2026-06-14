from models.movie_recommender import MovieRecommender
from services.omdb_service import OMDbService
from typing import List, Dict

class RecommendationService:
    def __init__(self, api_key: str):
        self.movie_recommender = MovieRecommender()
        self.omdb = OMDbService(api_key)

    def recommend_movies_for_emotion(self, emotion: str) -> List[Dict]:
        titles = self.movie_recommender.get_titles(emotion)
        recommendations = []
        for title in titles[:5]:
            details = self.omdb.fetch_movie(title)
            details['emotion'] = emotion
            recommendations.append(details)
        return recommendations
