from app.models.popularity_model import get_personalized_recommendations

def get_popular_recommendations(user_id: int):
    return get_personalized_recommendations(user_id=user_id, top_n=5)