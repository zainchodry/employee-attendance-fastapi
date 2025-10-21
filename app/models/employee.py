from app.database import Base
from sqlalchemy import Column, String, Integer, ForeignKey, Boolean, DateTime
from datetime import datetime
from sqlalchemy.orm import relationship


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("users.id"))
    check_in = Column(DateTime, default=datetime.utcnow)
    check_out = Column(DateTime, nullable=True)
    date = Column(String)
    present = Column(Boolean, default=True)

    employee = relationship("User", back_populates="attendance_records")
