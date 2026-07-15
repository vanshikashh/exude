from pydantic import BaseModel, EmailStr
from typing import Optional, Literal
from datetime import datetime


# ---------- Users ----------

class UserCreate(BaseModel):
    email: EmailStr
    display_name: Optional[str] = None


class UserOut(BaseModel):
    id: str
    email: EmailStr
    display_name: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Uploads ----------

UploadCategory = Literal["outfit", "wardrobe", "inspiration"]


class UploadOut(BaseModel):
    id: str
    user_id: str
    category: UploadCategory
    filename: str
    storage_path: str
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Wardrobe ----------

class WardrobeItem(BaseModel):
    id: str
    name: str
    category: str
    tag: str
    image_url: Optional[str] = None


# ---------- Style profile ----------

class AestheticTag(BaseModel):
    name: str
    weight: int
    color: str


class ColorSwatch(BaseModel):
    hex: str
    name: str


class StyleProfileOut(BaseModel):
    user_id: str
    style_title: str
    dna_score: int
    aesthetic_tags: list[AestheticTag]
    color_palette: list[ColorSwatch]
    favourite_silhouettes: list[str]
    favourite_materials: list[str]


# ---------- Recommendations ----------

class OutfitRecommendation(BaseModel):
    id: str
    title: str
    occasion: str
    pieces: list[str]
    match_score: int


class RecommendationList(BaseModel):
    user_id: str
    recommendations: list[OutfitRecommendation]
