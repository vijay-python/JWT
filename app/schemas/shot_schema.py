from pydantic import BaseModel
from typing import Optional



class Shot_get(BaseModel):
    id : int
    studio_id :int
    shot_code :int
    shot_path :str
    frame_range : int
    description : Optional[str]
    created_by :Optional[int]
    last_updated_by : Optional[int]


class ShotCreate(BaseModel):
    studio_id :int
    shot_code :int
    shot_path :str
    frame_range : int
    description : Optional[str]


class ShotUpdate(BaseModel):
    shot_code : int
    shot_path  : int
    frame_range  : int
    description  :int


class ShotResponse(ShotCreate):
    id: int

    class Config:
        from_attributes = True