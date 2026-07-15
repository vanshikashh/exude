"""
Placeholder ML service.

Every function here returns hard-coded / randomised dummy data with the
exact shape the real ML pipeline will eventually produce. This lets the
frontend and API contracts get built now, and lets each function below
be swapped for a real model call later without touching any caller.

Planned real implementation:
    extract_style_features   -> FashionCLIP / CLIP embeddings + attribute CV models
    generate_style_embedding -> personal embedding aggregated over a user's uploads
    recommend_outfits        -> vector similarity search over the wardrobe + embedding
"""

import random
from typing import Literal

UploadCategory = Literal["outfit", "wardrobe", "inspiration"]

_AESTHETIC_POOL = [
    ("Dark Feminine", "#C1573F"),
    ("Minimalist", "#3E5062"),
    ("Y2K", "#B99A5B"),
    ("Vintage", "#6E7A5E"),
    ("Streetwear", "#8A8A94"),
]

_PALETTE_POOL = [
    {"hex": "#1B1418", "name": "Charcoal Umber"},
    {"hex": "#C1573F", "name": "Burnt Clay"},
    {"hex": "#B99A5B", "name": "Antique Gold"},
    {"hex": "#6E7A5E", "name": "Dried Sage"},
    {"hex": "#DAD5C8", "name": "Bone"},
]

_SILHOUETTES = [
    "Fitted blazer, sharp shoulder",
    "Bias-cut slip dress",
    "Wide-leg trouser",
    "Cropped cardigan",
    "Oversized denim jacket",
]

_MATERIALS = ["Silk charmeuse", "Brushed wool", "Distressed leather", "Ribbed knit"]

_STYLE_TITLES = [
    "The Quiet Maximalist",
    "Modern Romantic",
    "Off-Duty Editorial",
    "Structured Nostalgic",
]


def extract_style_features(image_path: str, category: UploadCategory) -> dict:
    """
    TODO: replace with FashionCLIP / attribute-extraction model.
    Returns dummy per-image feature tags.
    """
    return {
        "image_path": image_path,
        "category": category,
        "detected_tags": random.sample([t for t, _ in _AESTHETIC_POOL], k=2),
        "dominant_color": random.choice(_PALETTE_POOL)["hex"],
        "confidence": round(random.uniform(0.7, 0.98), 2),
    }


def generate_style_embedding(user_id: str) -> dict:
    """
    TODO: replace with a real vector embedding aggregated across a user's
    uploads (CLIP-style vector + vector DB upsert).
    Returns a dummy fixed-length vector plus a human-readable profile.
    """
    weights = sorted(
        [random.randint(5, 35) for _ in _AESTHETIC_POOL], reverse=True
    )
    total = sum(weights) or 1
    normalised = [round(w / total * 100) for w in weights]

    aesthetic_tags = [
        {"name": name, "weight": w, "color": color}
        for (name, color), w in zip(_AESTHETIC_POOL, normalised)
    ]

    return {
        "user_id": user_id,
        "embedding_dim": 512,
        "embedding_preview": [round(random.uniform(-1, 1), 4) for _ in range(8)],
        "style_title": random.choice(_STYLE_TITLES),
        "dna_score": random.randint(60, 95),
        "aesthetic_tags": aesthetic_tags,
        "color_palette": _PALETTE_POOL,
        "favourite_silhouettes": random.sample(_SILHOUETTES, k=4),
        "favourite_materials": random.sample(_MATERIALS, k=len(_MATERIALS)),
    }


def recommend_outfits(user_id: str, limit: int = 4) -> list[dict]:
    """
    TODO: replace with vector similarity search against the wardrobe,
    filtered/ranked by the user's style embedding.
    Returns dummy outfit recommendations.
    """
    occasions = ["Evening, low-key", "Daytime, layered", "Weekend, off-duty", "Dinner"]
    outfits = []
    for i in range(limit):
        outfits.append(
            {
                "id": f"r{i + 1}",
                "title": f"Look {i + 1}: {random.choice(_SILHOUETTES)}",
                "occasion": random.choice(occasions),
                "pieces": random.sample(_SILHOUETTES, k=2),
                "match_score": random.randint(70, 95),
            }
        )
    return sorted(outfits, key=lambda o: o["match_score"], reverse=True)
