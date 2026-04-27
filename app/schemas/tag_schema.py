from pydantic import BaseModel
from typing import Optional



class Tag_get(BaseModel):
    id : int
    studio_id :int
    tag_name : str
    description : Optional[str]
    created_by :Optional[int]
    last_updated_by : Optional[int]


class TagCreate(BaseModel):
    studio_id: int
    tag_name: str
    description: str


class TagUpdate(BaseModel):
    tag_name: str
    description: str


class TagResponse(TagCreate):
    id: int

    class Config:
        from_attributes = True