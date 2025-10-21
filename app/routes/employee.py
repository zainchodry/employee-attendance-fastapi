from sqlalchemy.orm import Session
from app.models import *
from app.schemas import *
from app.utils.jwt_handler import *
from fastapi import APIRouter, HTTPException, Depends, status
from datetime import datetime


router = APIRouter()


@router.post("/checkin")
def check_in(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    today = datetime.utcnow().strftime("%Y-%m-%d")
    record = db.query(Attendance).filter_by(employee_id=current_user.id, date=today).first()
    if record:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User Already Check-In")
    
    new_record = Attendance(employee_id=current_user.id, date=today)
    db.add(new_record)
    db.commit()
    return {"message": "Check-In Successful"}





@router.post("/checkout")
def check_out(current_user:User = Depends(get_current_user), db:Session = Depends(get_db)):
    today = datetime.utcnow().strftime("%Y-%m-%d")
    record = db.query(Attendance).filter_by(employee_id = current_user.id, date=today).first()
    if not record:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "User Cannot CheckIn")
    
    if record.check_out:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "User Already CheckOut")
    
    record.check_out = datetime.utcnow()
    db.commit()
    return {"message":"Check-Out Successfully"}


