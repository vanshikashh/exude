"""
Image storage service.

Prototype phase: saves files to a local ./uploads directory and returns
a fake storage path. Swap the body of `save_image` for S3 / Supabase
Storage / GCS later — the function signature and return shape stay the same,
so nothing calling it needs to change.
"""

import os
import uuid
from fastapi import UploadFile

UPLOAD_ROOT = os.path.join(os.path.dirname(__file__), "..", "..", "uploads")


def _ensure_dir(category: str) -> str:
    path = os.path.join(UPLOAD_ROOT, category)
    os.makedirs(path, exist_ok=True)
    return path


async def save_image(file: UploadFile, category: str, user_id: str) -> dict:
    """Persist an uploaded image and return metadata about where it landed."""
    directory = _ensure_dir(category)
    ext = os.path.splitext(file.filename or "")[1] or ".jpg"
    stored_name = f"{user_id}_{uuid.uuid4().hex}{ext}"
    destination = os.path.join(directory, stored_name)

    contents = await file.read()
    with open(destination, "wb") as f:
        f.write(contents)

    return {
        "filename": file.filename or stored_name,
        "storage_path": destination,
        "category": category,
        "size_bytes": len(contents),
    }
