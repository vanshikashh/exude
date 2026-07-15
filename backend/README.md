# Exude — Backend

FastAPI backend with a real ML layer built on pretrained CLIP — no training
required. If the ML dependencies aren't installed, every ML endpoint falls
back to the same placeholder JSON the prototype shipped with, so the API
never breaks.

## Run locally (placeholder ML)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

## Turn on the real ML layer

```bash
pip install -r requirements-ml.txt
uvicorn app.main:app --reload
```

Check `GET /health` — `ml_ready` flips to `true` once torch/transformers are
installed. The first image you upload downloads the CLIP checkpoint
(`openai/clip-vit-base-patch32`, ~600MB) from Hugging Face, so the machine
needs normal internet access at that point; after that it's cached locally.

What happens on upload once ML is on:
1. `POST /uploads` saves the file, then calls `extract_style_features`, which
   encodes the image with CLIP and zero-shot classifies it against the
   aesthetic vocabulary (Dark Feminine, Minimalist, Y2K, Vintage, Streetwear),
   extracts dominant colours, and stores the embedding in a local vector
   store (`backend/embeddings_store.json`).
2. `GET /style-profile/{user_id}` averages that user's stored embeddings into
   one "style embedding", re-scores the aesthetic tags, silhouettes, and
   materials against it, and reads the palette back from their own images.
3. `GET /recommendations/{user_id}` ranks their stored *wardrobe* uploads by
   cosine similarity to their style embedding.

## Structure

```
app/
├── main.py                 # FastAPI app, router registration, CORS
├── api/
│   ├── users.py            # POST /users, GET /users/{id}
│   ├── uploads.py          # POST /uploads — now also runs the ML pipeline
│   ├── wardrobe.py         # GET /wardrobe/{user_id}
│   ├── style_profile.py    # GET/POST /style-profile/{user_id}
│   └── recommendations.py  # GET /recommendations/{user_id}
├── models/
│   └── schemas.py          # Pydantic request/response models
├── services/
│   ├── image_service.py    # File storage (local disk now, S3/Supabase later)
│   ├── embeddings.py       # CLIP image encoding + zero-shot classification
│   ├── color_extractor.py  # Dominant colour extraction (PIL, no model)
│   ├── vector_store.py     # Local JSON vector store + cosine similarity
│   └── ml_service.py       # Orchestrates the above, with dummy fallbacks
└── database/
    └── db.py               # SQLAlchemy models + session (SQLite now, Postgres later)
```

## Swapping in something bigger later

- `app/services/embeddings.py` — swap `openai/clip-vit-base-patch32` for
  FashionCLIP or a fine-tuned checkpoint; same function signatures.
- `app/services/vector_store.py` — swap the local JSON file for a real vector
  DB (Pinecone, Weaviate, pgvector) behind the same `upsert_item` /
  `cosine_search` calls. Nothing calling either module needs to change.
