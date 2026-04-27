from pydantic import BaseModel, EmailStr
from typing import Optional



# Common fields
class UserBase(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password : str

class Userres(BaseModel):
    id : int
    first_name: str
    last_name: str
    email: EmailStr


# For creating user
class UserCreate(UserBase):
    pass


# Response (GET)
class UserResponse(UserBase):
    id: int
    is_active: int
    is_deleted: int

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    useremail: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional['int']=None