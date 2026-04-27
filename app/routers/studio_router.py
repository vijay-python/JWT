from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.studio_schema import StudioCreate, StudioBase
from ..services import studio_service
from app import Oauth2, models

router = APIRouter(prefix="/studios", tags=["Studios"])


@router.get("/all")
def get_all(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(Oauth2.get_current_user)  # ✅ JWT
):
    return studio_service.get_studios(db)


@router.post("/create")
def create(
    studio: StudioCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(Oauth2.get_current_user)  # ✅ JWT
):
    return studio_service.create_studio(db, studio)


@router.get("/{studio_id}")
def get_one(
    studio_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(Oauth2.get_current_user)  # ✅ JWT
):
    return studio_service.get_studio(db, studio_id)


@router.put("/{studio_id}", response_model=StudioBase)
def update(
    studio_id: int,
    studio: StudioBase,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(Oauth2.get_current_user)  # ✅ JWT
):
    return studio_service.update_studio(studio_id, studio, db)


@router.delete("/{studio_id}")
def delete(
    studio_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(Oauth2.get_current_user)  # ✅ JWT
):
    return studio_service.delete_studio(db, studio_id)