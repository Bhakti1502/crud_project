from sqlalchemy import Column, Integer, Text, Boolean
from database import Base

class Subject(Base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(Text)