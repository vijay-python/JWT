from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas.user_schema import UserCreate,UserBase,Userres
from ..services import user_service

router = APIRouter(
    prefix="/users",
    tags=["Users"]
    )


@router.get("/all",response_model= list[Userres])
def get_all(db: Session = Depends(get_db)):
    return user_service.get_users(db)

@router.post("/create",response_model= Userres)
def create(user: UserCreate, db: Session = Depends(get_db)):
    return user_service.create_user(db, user)


@router.get("/{id}",response_model= Userres)
def get_one(id: int, db: Session = Depends(get_db)):
    return user_service.get_user_id(db, id)


@router.put("/{id}",response_model= Userres)
def update(id: int, user: UserBase, db: Session = Depends(get_db)):
    return user_service.update_user(db,user, id)


@router.delete("/{id}")
def delete(id: int, db: Session = Depends(get_db)):
    return user_service.delete_user(db, id)

