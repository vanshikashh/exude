from fastapi import APIRouter, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session

from app.database.db import get_db, UploadedImage
from app.models.schemas import UploadOut, UploadCategory
from app.services.image_service import save_image
<<<<<<< HEAD
from app.services.ml_service import extract_style_features
=======
>>>>>>> 5d370df902f89459bfe90f06b5619efdbad5a85d

router = APIRouter(prefix="/uploads", tags=["uploads"])


@router.post("", response_model=UploadOut)
async def upload_image(
    user_id: str = Form(...),
    category: UploadCategory = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    saved = await save_image(file, category, user_id)

    record = UploadedImage(
        user_id=user_id,
        category=saved["category"],
        filename=saved["filename"],
        storage_path=saved["storage_path"],
    )
    db.add(record)
    db.commit()
    db.refresh(record)
<<<<<<< HEAD

    # Feed the ML pipeline: computes a CLIP embedding + tags and stores it in
    # the vector store when ML deps are installed, otherwise this is a no-op
    # that returns dummy data (see app/services/ml_service.py).
    extract_style_features(
        image_path=saved["storage_path"],
        category=category,
        user_id=user_id,
        item_id=record.id,
    )

=======
>>>>>>> 5d370df902f89459bfe90f06b5619efdbad5a85d
    return record


@router.get("/{user_id}", response_model=list[UploadOut])
def list_uploads(user_id: str, db: Session = Depends(get_db)):
    return db.query(UploadedImage).filter(UploadedImage.user_id == user_id).all()
