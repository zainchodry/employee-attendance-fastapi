from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from app.models import User, Attendance
from app.database import *
from app.utils.jwt_handler import *



router = APIRouter(prefix="/reports", tags=["Reports"])



@router.get("/monthly/{employee_id}")
def monthly_report(employee_id:int, current_user:User = Depends(get_current_user), db:Session = Depends(get_db)):
    if current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "Only Admin can see the Monthly Report")
    month = datetime.utcnow().strftime("%y-%m")
    records = db.query(Attendance).filter(Attendance.employee_id == current_user.id, Attendance.date.like(f"{month}%")).all()
    return {
        "employee_id": employee_id,
        "month": month,
        "days_present": len(records),
        "records": records
    }


