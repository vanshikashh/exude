from fastapi import APIRouter

from app.models.schemas import WardrobeItem

router = APIRouter(prefix="/wardrobe", tags=["wardrobe"])

# TODO: replace with a real query against uploaded "wardrobe" category images,
# joined with attribute-extraction results from ml_service.extract_style_features.
_DUMMY_WARDROBE = [
    {"id": "w1", "name": "Black leather blazer", "category": "Outerwear", "tag": "Dark Feminine"},
    {"id": "w2", "name": "Ivory silk slip dress", "category": "Dresses", "tag": "Minimalist"},
    {"id": "w3", "name": "Low-rise cargo trousers", "category": "Bottoms", "tag": "Y2K"},
    {"id": "w4", "name": "Cream brushed-wool coat", "category": "Outerwear", "tag": "Minimalist"},
    {"id": "w5", "name": "Ribbed knit halter", "category": "Tops", "tag": "Dark Feminine"},
    {"id": "w6", "name": "Vintage denim trucker", "category": "Outerwear", "tag": "Vintage"},
]


@router.get("/{user_id}", response_model=list[WardrobeItem])
def get_wardrobe(user_id: str):
    return _DUMMY_WARDROBE
