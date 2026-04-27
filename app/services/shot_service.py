from sqlalchemy.orm import Session
from app.models import Tag, User, Studio,Shot
from fastapi import HTTPException, status
from typing import List


def get_shots(db:Session,user_id:int):
    try:
        if not db.query(User).filter(User.id == user_id).first():
            raise HTTPException(status_code= 404,detail = "User not found")
        return db.query(Shot).filter(Shot.is_deleted == 0).all()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))
    


def get_shot_id(db: Session, id: int, user_id: int):
    try:
        if not db.query(User).filter(User.id == user_id).first():
            raise HTTPException(status_code=404, detail="User not found")
        shot = db.query(Shot).filter(Shot.id == id, Shot.is_deleted == 0).first()
        if not shot:
            raise HTTPException(status_code=404, detail="Tag not found")
        shot.last_updated_by = user_id
        return shot
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))
    

def create_shots(db: Session, shots: List, user_id: int):
    try:
        new_shots = []
        for shot in shots:
            studio = db.query(Studio).filter(Studio.studio_id == shot.studio_id).first()
            if not studio:
                raise HTTPException(status_code=404, detail=f"Studio {shot.studio_id} not found")
            new_shot = Shot(**shot.dict())
            new_shot.created_by = user_id
            new_shot.last_updated_by = user_id
            db.add(new_shot)
            new_shots.append(new_shot)
        db.commit()
        for s in new_shots:
            db.refresh(s)
        return new_shots
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))


def update_shot(db: Session, shot_id: int, shot, user_id: int):
    try:
        db_shot = db.query(Shot).filter(Shot.id == shot_id, Shot.is_deleted == 0).first()
        if not db_shot:
            raise HTTPException(status_code=404, detail="Tag not found")
        for key, value in shot.dict().items():
            setattr(db_shot, key, value)
        db_shot.last_updated_by = user_id
        db.commit()
        db.refresh(db_shot)
        return db_shot
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def delete_shot(db: Session, id: int, user_id: int):
    try:
        db_shot = db.query(Shot).filter(Shot.id == id, Shot.is_deleted == 0).first()
        if not db_shot:
            raise HTTPException(status_code=404, detail="Tag not found")
        db_shot.is_deleted = 1
        db_shot.last_updated_by = user_id
        db.commit()
        db.refresh(db_shot)
        return db_shot
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))