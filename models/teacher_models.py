from sqlalchemy import Column, ForeignKey, Integer, String, Boolean
from database import Base

class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    full_name = Column(String)
    subject = Column(String)
    active = Column(Boolean, default=True)