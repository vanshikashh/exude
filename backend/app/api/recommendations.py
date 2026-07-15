from fastapi import APIRouter

from app.models.schemas import RecommendationList
from app.services.ml_service import recommend_outfits

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/{user_id}", response_model=RecommendationList)
def get_recommendations(user_id: str, limit: int = 4):
    outfits = recommend_outfits(user_id, limit=limit)
    return RecommendationList(user_id=user_id, recommendations=outfits)
