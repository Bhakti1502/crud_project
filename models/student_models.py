from sqlalchemy import Column, Integer, Text, Boolean
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(Text)
    email = Column(Text)
    age = Column(Integer)
    active = Column(Boolean, default=True)
    user_id = Column(Integer),
    teacher_id = Column(Integer)