from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from sqlalchemy.sql import func

from database import Base

class Admission(Base):

    __tablename__ = "admissions"

    id = Column(Integer, primary_key=True, index=True)

    student_name = Column(String, nullable=False)
    parent_name = Column(String, nullable=False)

    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)

    age = Column(Integer, nullable=False)

    class_name = Column(String, nullable=False)

    address = Column(Text)
    previous_school = Column(Text)

    status = Column(String, default="pending")

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )