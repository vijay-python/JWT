from sqlalchemy.orm import Session
from ..models import Studio
from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError


def create_studio(db: Session, studio):
    try:
        new_studio = Studio(**studio.dict())
        db.add(new_studio)
        db.commit()
        db.refresh(new_studio)
        return new_studio

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Studio already exists or invalid data")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def get_studios(db: Session):
    try:
        return db.query(Studio).all()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def get_studio(db: Session, studio_id: int):
    try:
        studio = db.query(Studio).filter(Studio.studio_id == studio_id).first()
        if not studio:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Studio not found")
        return studio
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def update_studio(studio_id: int, studio, db: Session):
    try:
        db_studio = db.query(Studio).filter(Studio.studio_id == studio_id).first()
        if not db_studio:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Studio not found")
        for key, value in studio.dict().items():
            setattr(db_studio, key, value)
        db.commit()
        db.refresh(db_studio)
        return db_studio
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def delete_studio(db: Session, studio_id: int):
    try:
        db_studio = db.query(Studio).filter(Studio.studio_id == studio_id).first()
        if not db_studio:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Studio not found")
        db.delete(db_studio)
        db.commit()
        return {"message": "Studio deleted successfully"}
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Cannot delete studio because it is linked with tags")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))