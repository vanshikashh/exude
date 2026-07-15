from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.db import init_db
from app.api import users, uploads, wardrobe, style_profile, recommendations
<<<<<<< HEAD
from app.services.ml_service import ml_ready
=======
>>>>>>> 5d370df902f89459bfe90f06b5619efdbad5a85d

app = FastAPI(
    title="Exude API",
    description="Product-shell backend for Exude. ML endpoints currently "
    "return placeholder data — see app/services/ml_service.py.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def root():
    return {"status": "ok", "service": "exude-api"}


@app.get("/health")
def health():
<<<<<<< HEAD
    return {"status": "healthy", "ml_ready": ml_ready()}
=======
    return {"status": "healthy"}
>>>>>>> 5d370df902f89459bfe90f06b5619efdbad5a85d


app.include_router(users.router)
app.include_router(uploads.router)
app.include_router(wardrobe.router)
app.include_router(style_profile.router)
app.include_router(recommendations.router)
