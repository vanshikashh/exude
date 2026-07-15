"""
Minimal local vector store.

Persists embeddings + metadata to a JSON file on disk and does cosine
similarity search in-memory with numpy. This is a stand-in for a real
vector DB (Pinecone, Weaviate, pgvector) — swap `_load`/`_save`/`cosine_search`
for real client calls later; every caller only depends on this module's
function signatures.
"""

import json
import os
import numpy as np

_STORE_PATH = os.path.join(
    os.path.dirname(__file__), "..", "..", "embeddings_store.json"
)


def _load() -> dict:
    if not os.path.exists(_STORE_PATH):
        return {}
    with open(_STORE_PATH) as f:
        return json.load(f)


def _save(data: dict) -> None:
    with open(_STORE_PATH, "w") as f:
        json.dump(data, f)


def upsert_item(user_id: str, item_id: str, embedding, metadata: dict) -> None:
    data = _load()
    data.setdefault(user_id, {})[item_id] = {
        "embedding": np.asarray(embedding).tolist(),
        "metadata": metadata,
    }
    _save(data)


def get_user_items(user_id: str, category: str | None = None) -> dict:
    items = _load().get(user_id, {})
    if category is None:
        return items
    return {
        item_id: entry
        for item_id, entry in items.items()
        if entry["metadata"].get("category") == category
    }


def user_mean_embedding(user_id: str):
    """Aggregate embedding across all of a user's uploads (their 'style embedding')."""
    items = _load().get(user_id, {})
    if not items:
        return None
    vectors = [np.asarray(v["embedding"]) for v in items.values()]
    mean = np.mean(vectors, axis=0)
    return mean / (np.linalg.norm(mean) + 1e-8)


def cosine_search(query_vector, candidates: dict, top_k: int = 4) -> list[tuple]:
    scored = []
    for item_id, entry in candidates.items():
        vec = np.asarray(entry["embedding"])
        sim = float(np.dot(query_vector, vec))
        scored.append((item_id, sim, entry["metadata"]))
    scored.sort(key=lambda row: -row[1])
    return scored[:top_k]
