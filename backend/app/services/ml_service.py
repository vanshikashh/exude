"""
ML service.

Real implementation, built on pretrained CLIP (no training required):

    extract_style_features   -> CLIP image embedding + zero-shot aesthetic /
                                 silhouette / material tags + dominant colours.
                                 Stores the embedding in the local vector store.
    generate_style_embedding -> aggregates a user's stored embeddings into one
                                 "style embedding", re-scores aesthetic tags
                                 against it, and reads back the palette from
                                 the images that make up that average.
    recommend_outfits        -> cosine similarity between the user's style
                                 embedding and their stored wardrobe items.

If the ML dependencies aren't installed yet (torch/transformers/Pillow) or a
user has no uploads stored, every function falls back to the same dummy data
the prototype shipped with, so the API never breaks — install
`requirements-ml.txt` and start uploading images to switch it on for real.
"""

import random
from typing import Literal, Optional

from app.services import embeddings, vector_store
from app.services.color_extractor import dominant_colors

UploadCategory = Literal["outfit", "wardrobe", "inspiration"]

_AESTHETIC_POOL = [
    ("Dark Feminine", "#C1573F"),
    ("Minimalist", "#3E5062"),
    ("Y2K", "#B99A5B"),
    ("Vintage", "#6E7A5E"),
    ("Streetwear", "#8A8A94"),
]
_LABEL_TO_DISPLAY = {
    "dark feminine": "Dark Feminine",
    "minimalist": "Minimalist",
    "y2k": "Y2K",
    "vintage": "Vintage",
    "streetwear": "Streetwear",
}
_LABEL_TO_COLOR = {name.lower(): color for name, color in _AESTHETIC_POOL}

_PALETTE_NAMES = {
    "#1B1418": "Charcoal Umber",
    "#C1573F": "Burnt Clay",
    "#B99A5B": "Antique Gold",
    "#6E7A5E": "Dried Sage",
    "#DAD5C8": "Bone",
}
_SILHOUETTES = [
    "Fitted blazer, sharp shoulder",
    "Bias-cut slip dress",
    "Wide-leg trouser",
    "Cropped cardigan",
    "Oversized denim jacket",
    "Pleated midi skirt",
]
_MATERIALS = ["Silk charmeuse", "Brushed wool", "Distressed leather", "Ribbed knit"]
_STYLE_TITLES = [
    "The Quiet Maximalist",
    "Modern Romantic",
    "Off-Duty Editorial",
    "Structured Nostalgic",
]


def ml_ready() -> bool:
    return embeddings.is_available()


# ---------------------------------------------------------------------------
# extract_style_features
# ---------------------------------------------------------------------------

def extract_style_features(
    image_path: str,
    category: UploadCategory,
    user_id: Optional[str] = None,
    item_id: Optional[str] = None,
) -> dict:
    if not embeddings.is_available():
        return _dummy_features(image_path, category)

    try:
        vector = embeddings.encode_image(image_path)
    except Exception:
        # Bad file path, corrupt image, first-run download failure, etc.
        return _dummy_features(image_path, category)

    aesthetic_matches = embeddings.zero_shot_classify(
        vector, embeddings.AESTHETIC_LABELS, top_k=2
    )
    colors = dominant_colors(image_path, k=3)

    result = {
        "image_path": image_path,
        "category": category,
        "detected_tags": [_LABEL_TO_DISPLAY[label] for label, _ in aesthetic_matches],
        "dominant_color": colors[0] if colors else "#1B1418",
        "confidence": round(aesthetic_matches[0][1], 3) if aesthetic_matches else None,
    }

    if user_id and item_id:
        vector_store.upsert_item(
            user_id,
            item_id,
            vector,
            metadata={
                "category": category,
                "image_path": image_path,
                "tags": result["detected_tags"],
                "colors": colors,
            },
        )

    return result


def _dummy_features(image_path: str, category: UploadCategory) -> dict:
    return {
        "image_path": image_path,
        "category": category,
        "detected_tags": random.sample([t for t, _ in _AESTHETIC_POOL], k=2),
        "dominant_color": random.choice(list(_PALETTE_NAMES)),
        "confidence": round(random.uniform(0.7, 0.98), 2),
    }


# ---------------------------------------------------------------------------
# generate_style_embedding
# ---------------------------------------------------------------------------

def generate_style_embedding(user_id: str) -> dict:
    if not embeddings.is_available():
        return _dummy_style_embedding(user_id)

    mean_vector = vector_store.user_mean_embedding(user_id)
    if mean_vector is None:
        # No uploads processed for this user yet — nothing to aggregate.
        return _dummy_style_embedding(user_id)

    aesthetic_scores = embeddings.zero_shot_classify(
        mean_vector, embeddings.AESTHETIC_LABELS, top_k=len(embeddings.AESTHETIC_LABELS)
    )
    total = sum(max(score, 0) for _, score in aesthetic_scores) or 1
    aesthetic_tags = [
        {
            "name": _LABEL_TO_DISPLAY[label],
            "weight": round(max(score, 0) / total * 100),
            "color": _LABEL_TO_COLOR[label],
        }
        for label, score in aesthetic_scores
    ]

    silhouette_matches = embeddings.zero_shot_classify(
        mean_vector, embeddings.SILHOUETTE_LABELS, top_k=4
    )
    material_matches = embeddings.zero_shot_classify(
        mean_vector, embeddings.MATERIAL_LABELS, top_k=4
    )

    all_items = vector_store.get_user_items(user_id)
    seen_colors = []
    for entry in all_items.values():
        seen_colors.extend(entry["metadata"].get("colors", []))
    palette = [
        {"hex": c, "name": _PALETTE_NAMES.get(c, "Custom")}
        for c in list(dict.fromkeys(seen_colors))[:5]
    ] or [{"hex": h, "name": n} for h, n in _PALETTE_NAMES.items()]

    top_score = aesthetic_tags[0]["weight"] if aesthetic_tags else 0

    return {
        "user_id": user_id,
        "embedding_dim": len(mean_vector),
        "embedding_preview": [round(float(x), 4) for x in mean_vector[:8]],
        "style_title": random.choice(_STYLE_TITLES),
        "dna_score": min(60 + top_score // 2, 98),
        "aesthetic_tags": aesthetic_tags,
        "color_palette": palette,
        "favourite_silhouettes": [label.capitalize() for label, _ in silhouette_matches],
        "favourite_materials": [label.capitalize() for label, _ in material_matches],
    }


def _dummy_style_embedding(user_id: str) -> dict:
    weights = sorted([random.randint(5, 35) for _ in _AESTHETIC_POOL], reverse=True)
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
        "color_palette": [{"hex": h, "name": n} for h, n in _PALETTE_NAMES.items()],
        "favourite_silhouettes": random.sample(_SILHOUETTES, k=4),
        "favourite_materials": random.sample(_MATERIALS, k=len(_MATERIALS)),
    }


# ---------------------------------------------------------------------------
# recommend_outfits
# ---------------------------------------------------------------------------

def recommend_outfits(user_id: str, limit: int = 4) -> list[dict]:
    if not embeddings.is_available():
        return _dummy_recommendations(limit)

    style_vector = vector_store.user_mean_embedding(user_id)
    wardrobe_items = vector_store.get_user_items(user_id, category="wardrobe")
    if style_vector is None or not wardrobe_items:
        return _dummy_recommendations(limit)

    ranked = vector_store.cosine_search(style_vector, wardrobe_items, top_k=limit)
    outfits = []
    occasions = ["Evening, low-key", "Daytime, layered", "Weekend, off-duty", "Dinner"]
    for i, (item_id, score, metadata) in enumerate(ranked):
        outfits.append(
            {
                "id": item_id,
                "title": f"Built around {metadata.get('tags', ['this piece'])[0]}",
                "occasion": occasions[i % len(occasions)],
                "pieces": metadata.get("tags", []) or ["Wardrobe piece"],
                "match_score": round(max(min(score, 1.0), 0.0) * 100),
            }
        )
    return outfits


def _dummy_recommendations(limit: int) -> list[dict]:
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
