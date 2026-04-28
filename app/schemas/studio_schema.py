from pydantic import BaseModel


class StudioBase(BaseModel):
    studio_name: str


class StudioCreate(StudioBase):
    pass

class StudioResponse(StudioBase):
    id: int

    class Config:
        from_attributes = True