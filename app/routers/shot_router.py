from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app import database, Oauth2, models
from app.services import shot_service
from app.schemas.tag_schema import TagUpdate, Tag_get,TagCreate

router = APIRouter(prefix="/tags", tags=["Tags"])


@router.get("/all", response_model=List[Tag_get])
def get_all(db: Session = Depends(database.get_db),current_user: models.User = Depends(Oauth2.get_current_user)):
    return shot_service.get_shot(db, current_user.id)


@router.get("/{id}", response_model=Tag_get)
def get_one(id: int,db: Session = Depends(database.get_db),current_user: models.User = Depends(Oauth2.get_current_user)):
    return shot_service.get_shot_id(db, id, current_user.id)


@router.post("/create",response_model=Tag_get)
def create_tag(tag: TagCreate,db: Session = Depends(database.get_db),current_user: models.User = Depends(Oauth2.get_current_user)):
    return shot_service.create_shot(db, tag, current_user.id)


@router.put("/{id}",response_model=Tag_get)
def update(id: int,tag: TagUpdate,db: Session = Depends(database.get_db),current_user: models.User = Depends(Oauth2.get_current_user)):
    return shot_service.update_shot(db, id, tag, current_user.id)


@router.delete("/{id}")
def delete(id: int,db: Session = Depends(database.get_db),current_user: models.User = Depends(Oauth2.get_current_user)):
    return shot_service.delete_shot(db, id, current_user.id)