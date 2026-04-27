from pydantic import BaseModel


# Common fields
class StudioBase(BaseModel):
    studio_name: str


# For creating studio
class StudioCreate(StudioBase):
    studio_id: int


# Response (GET)
class StudioResponse(StudioBase):
    # id: int
    studio_id: int

    class Config:
        from_attributes = True