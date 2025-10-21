from sqlalchemy.orm import Session
from app.models import User
from app.utils.jwt_handler import *
from app.database import *
from fastapi import APIRouter, HTTPException, Depends, status
from app.schemas import *



router = APIRouter()


@router.post("/login", response_model=Token)
def login(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or db_user.email != user.email:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Invalid Credentials")
    
    token = access_token({"sub":db_user.email})
    return {"access_token":token, "token_type":"bearer"}




@router.post("/register", response_model=UserOut)
def register(user:UserCreate, db:Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    if len(user.password) < 9:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "PAssword Must Be Greater Than 9 digits")
    
    new_user = User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user




