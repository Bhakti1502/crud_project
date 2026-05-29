from sqlalchemy import Column, Integer, Text, Boolean, DATE
from database import Base

class Marks(Base):
    __tablename__ = "marks"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer)
    subject_id = Column(Integer)
    marks = Column(Integer)
    exam_type = Column(Text)  # e.g., "Midterm", "Final"
    created_at = Column(DATE)  # Store as ISO format string for simplicity