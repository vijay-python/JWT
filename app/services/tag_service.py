from sqlalchemy.orm import Session
from app.models import Tag, User, Studio
from fastapi import HTTPException, status


def get_tags(db: Session, user_id: int):
    try:
        if not db.query(User).filter(User.id == user_id).first():
            raise HTTPException(status_code=404, detail="User not found")
        return db.query(Tag).filter(Tag.is_deleted == 0).all()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def get_tag_id(db: Session, id: int, user_id: int):
    try:
        if not db.query(User).filter(User.id == user_id).first():
            raise HTTPException(status_code=404, detail="User not found")
        tag = db.query(Tag).filter(Tag.id == id, Tag.is_deleted == 0).first()
        if not tag:
            raise HTTPException(status_code=404, detail="Tag not found")
        tag.last_updated_by = user_id
        return tag
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def create_tag(db: Session, tag, user_id: int):
    try:
        new_tag = Tag(**tag.dict())
        studio = db.query(Studio).filter(Studio.studio_id == tag.studio_id).first()
        if not studio:
            raise HTTPException(status_code=404, detail="Studio not found")
        new_tag.created_by = user_id
        new_tag.last_updated_by = user_id
        db.add(new_tag)
        db.commit()
        db.refresh(new_tag)
        return new_tag
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def update_tag(db: Session, tag_id: int, tag, user_id: int):
    try:
        db_tag = db.query(Tag).filter(Tag.id == tag_id, Tag.is_deleted == 0).first()
        if not db_tag:
            raise HTTPException(status_code=404, detail="Tag not found")
        for key, value in tag.dict().items():
            setattr(db_tag, key, value)
        db_tag.last_updated_by = user_id
        db.commit()
        db.refresh(db_tag)
        return db_tag
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))


def delete_tag(db: Session, id: int, user_id: int):
    try:
        db_tag = db.query(Tag).filter(Tag.id == id, Tag.is_deleted == 0).first()
        if not db_tag:
            raise HTTPException(status_code=404, detail="Tag not found")
        db_tag.is_deleted = 1
        db_tag.last_updated_by = user_id
        db.commit()
        db.refresh(db_tag)
        return db_tag
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))