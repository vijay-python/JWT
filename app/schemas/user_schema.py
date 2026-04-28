from pydantic import BaseModel, EmailStr,field_validator
from typing import Optional
import re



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


class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    password: str

    @field_validator("password")
    def validate_password(cls, v):
        if len(v) < 8:
            raise ValueError("Minimum 8 characters required")

        if not re.search(r'[A-Z]', v):
            raise ValueError("Must include uppercase letter")

        if not re.search(r'[a-z]', v):
            raise ValueError("Must include lowercase letter")

        if not re.search(r'\d', v):
            raise ValueError("Must include a number")

        if not re.search(r'[@$!%*?&]', v):
            raise ValueError("Must include a special character")

        return v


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