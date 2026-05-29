from sqlalchemy import Column, Integer, Text, Boolean, DATE
from database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer)
    date = Column(DATE) 
    status = Column(Boolean)  # True for present, False for absent