"""
Database placeholder.

For the prototype this uses SQLite so the app runs with zero setup.
Swap SQLALCHEMY_DATABASE_URL for a Postgres/Supabase connection string
when the real backend phase starts — nothing else in the app needs to change.
"""

from sqlalchemy import create_engine, Column, String, DateTime, JSON
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime, timezone
import uuid

SQLALCHEMY_DATABASE_URL = "sqlite:///./exude.db"
# Later: "postgresql://user:password@host:5432/exude"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def _uuid() -> str:
    return str(uuid.uuid4())


class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, default=_uuid)
    email = Column(String, unique=True, index=True)
    display_name = Column(String, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class UploadedImage(Base):
    __tablename__ = "uploaded_images"
    id = Column(String, primary_key=True, default=_uuid)
    user_id = Column(String, index=True)
    category = Column(String)  # "outfit" | "wardrobe" | "inspiration"
    filename = Column(String)
    storage_path = Column(String)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


class StyleProfile(Base):
    __tablename__ = "style_profiles"
    id = Column(String, primary_key=True, default=_uuid)
    user_id = Column(String, index=True, unique=True)
    style_title = Column(String, nullable=True)
    dna_score = Column(String, nullable=True)
    profile_json = Column(JSON, nullable=True)  # tags, palette, silhouettes, etc.
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))


def init_db() -> None:
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
