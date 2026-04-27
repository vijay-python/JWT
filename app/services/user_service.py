from sqlalchemy.orm import Session
from ..models import User
from app import utils
from fastapi import HTTPException, status


def create_user(db: Session, user):
    try:
        if db.query(User).filter(User.email == user.email).first():
            raise HTTPException(status_code=400,detail="User already exists")
        hashed_password = utils.hash_password(user.password)
        new_user = User(**user.dict())
        new_user.password = hashed_password
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))


def get_users(db: Session):
    try:
        return db.query(User).filter(User.is_deleted == 0).all()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def get_user_id(db: Session, id: int):
    try:
        user = db.query(User).filter(User.id == id,User.is_deleted == 0).first()
        if not user:
            raise HTTPException(status_code=404,detail="User not found")
        return user
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


def update_user(db: Session, user, id: int):
    try:
        db_user = db.query(User).filter(User.id == id,User.is_deleted == 0).first()
        if not db_user:
            raise HTTPException(status_code=404,detail="User not found")
        update_data = user.dict(exclude_unset=True)
        if "password" in update_data:
            update_data["password"] = utils.hash_password(update_data["password"])
        for key, value in update_data.items():
            setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
        return db_user
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))


def delete_user(db: Session, id: int):
    try:
        user = db.query(User).filter(
            User.id == id,
            User.is_deleted == 0
        ).first()
        if not user:
            raise HTTPException(status_code=404,detail="User not found")
        user.is_deleted = 1
        db.commit()
        db.refresh(user)
        return {"message": "User deleted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))