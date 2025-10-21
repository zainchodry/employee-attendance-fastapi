from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime




class UserCreate(BaseModel):
    username:str
    email:EmailStr
    password:str
    role:str



class UserOut(BaseModel):
    username:str
    email:EmailStr
    role:str

    class Config:
        from_attribute = True


class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"



class AttendanceCreate(BaseModel):
    pass

class AttendanceOut(BaseModel):
    id: int
    check_in: datetime
    check_out: Optional[datetime]
    date: str
    present: bool

    class Config:
        orm_mode = True


