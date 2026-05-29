from typing import Optional

from pydantic import BaseModel
from datetime import date

class UserCreate(BaseModel):
    username: str
    role: str
    email: str
    password: str
    mobile_number: str 

class UserLogin(BaseModel):
    email: str
    password: str

class UserUpdate(BaseModel):
    username: Optional[str] = None
    role: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    mobile_number: Optional[str] = None

class UserResponse(BaseModel):
    id: int
    username: str
    role: str
    email: str
    mobile_number: str

class MarkAttendance(BaseModel):

    student_id: int
    status: bool
    date: date

class UpdateAttendance(BaseModel):
    date: date
    status: bool

class AddMarks(BaseModel):
    id:int
    student_id: int
    subject_id: int
    marks : int
    exam_type : str
    created_at : date

class UpdateMarks(BaseModel):
    subject_id: int
    marks : int
    exam_type : str
    created_at : date


    class Config:
        from_attributes = True