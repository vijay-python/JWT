from sqlalchemy import Column, Integer, String, SmallInteger, ForeignKey, TIMESTAMP, func
from .database import Base

class User(Base):
    __tablename__ = "USER"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    password=Column(String,nullable=False)
    is_active = Column(SmallInteger, default=0)
    is_deleted = Column(SmallInteger, default=0)




class Studio(Base):
    __tablename__ = "studio_table"

    studio_id = Column(Integer,primary_key=True, nullable=False)
    studio_name = Column(String, nullable=False)


class Tag(Base):
    __tablename__ = "tag_table"

    id = Column(Integer, primary_key=True, index=True)
    studio_id = Column(Integer, ForeignKey("studio_table.studio_id"))
    tag_name = Column(String, nullable=False)
    description = Column(String, nullable=False)
    is_deleted = Column(SmallInteger, default=0)
    created_date = Column(TIMESTAMP, server_default=func.now())
    created_by = Column(Integer)
    last_updated_date = Column(TIMESTAMP, server_default=func.now())
    last_updated_by = Column(Integer)


class Shot(Base):
    __tablename__ = "shot"

    id = Column(Integer, primary_key=True, index=True)
    studio_id = Column(Integer, ForeignKey("studio_table.studio_id"))
    shot_id = Column(Integer,nullable = False)
    tag_id = Column(String,ForeignKey("tag_table.tag_name"))
    shot_code = Column(Integer,nullable = False)
    shot_path = Column(String, nullable=False)
    frame_range = Column(Integer,nullable = False)
    description = Column(String, nullable=False)
    is_deleted = Column(SmallInteger, default=0)
    created_date = Column(TIMESTAMP, server_default=func.now())
    created_by = Column(Integer)
    last_updated_date = Column(TIMESTAMP, server_default=func.now())
    last_updated_by = Column(Integer)