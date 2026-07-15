# Exude

A product shell for a personal fashion-identity app. Users upload outfits
they've worn, wardrobe pieces, and Pinterest-style inspiration; the app
returns an Exude profile, colour palette, favourite silhouettes, outfit
recommendations, and a shareable editorial poster.

**This is the pre-ML milestone.** Everything works end to end with
placeholder data. The ML layer (FashionCLIP/CLIP embeddings, attribute
extraction, vector similarity recommendations) plugs in later without
changing the frontend or the API contracts — see `backend/app/services/ml_service.py`.

```
exude/
├── frontend/     Next.js 15 + TypeScript + Tailwind CSS
└── backend/      FastAPI + SQLAlchemy (SQLite for now)
```

## Quickstart

**Backend** (http://localhost:8000, docs at `/docs`):
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend** (http://localhost:3000):
```bash
cd frontend
npm install
npm run dev
```

The frontend currently renders from its own mock data
(`frontend/src/lib/mockData.ts`) rather than calling the backend directly —
wiring `fetch` calls to the FastAPI routes is the natural next step once
you're ready to connect the two.

## Roadmap

1. **Week 1 (this milestone):** UI prototype — upload flow, dashboard,
   wardrobe gallery, recommendations, poster.
2. **Week 2–3:** Real backend + storage — Postgres/Supabase, image storage,
   user auth, frontend wired to live API responses.
3. **Week 4+:** ML layer — FashionCLIP embeddings, attribute extraction,
   vector similarity search for recommendations, personal style embeddings.
