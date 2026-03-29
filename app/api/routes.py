from fastapi import APIRouter
from app.services.recommender_service import get_popular_recommendations

router = APIRouter()

@router.get("/")
def home():
    return {"message": "Recommendation Engine API is running"}

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.get("/recommend/{user_id}")
def recommend(user_id: int):
    recommendations = get_popular_recommendations(user_id)
    return {
        "user_id": user_id,
        "recommendations": recommendations
    }