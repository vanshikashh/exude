from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db, StyleProfile
from app.models.schemas import StyleProfileOut
from app.services.ml_service import generate_style_embedding

router = APIRouter(prefix="/style-profile", tags=["style-profile"])


@router.get("/{user_id}", response_model=StyleProfileOut)
def get_style_profile(user_id: str):
    """
    Returns the user's style profile. Currently always regenerates from the
    placeholder ML service; once real embeddings exist this should read a
    cached profile from the database and only regenerate on new uploads.
    """
    data = generate_style_embedding(user_id)
    return StyleProfileOut(
        user_id=user_id,
        style_title=data["style_title"],
        dna_score=data["dna_score"],
        aesthetic_tags=data["aesthetic_tags"],
        color_palette=data["color_palette"],
        favourite_silhouettes=data["favourite_silhouettes"],
        favourite_materials=data["favourite_materials"],
    )


@router.post("/{user_id}/regenerate", response_model=StyleProfileOut)
def regenerate_style_profile(user_id: str, db: Session = Depends(get_db)):
    data = generate_style_embedding(user_id)

    existing = (
        db.query(StyleProfile).filter(StyleProfile.user_id == user_id).first()
    )
    if existing:
        existing.style_title = data["style_title"]
        existing.dna_score = str(data["dna_score"])
        existing.profile_json = data
    else:
        existing = StyleProfile(
            user_id=user_id,
            style_title=data["style_title"],
            dna_score=str(data["dna_score"]),
            profile_json=data,
        )
        db.add(existing)
    db.commit()

    return StyleProfileOut(
        user_id=user_id,
        style_title=data["style_title"],
        dna_score=data["dna_score"],
        aesthetic_tags=data["aesthetic_tags"],
        color_palette=data["color_palette"],
        favourite_silhouettes=data["favourite_silhouettes"],
        favourite_materials=data["favourite_materials"],
    )
