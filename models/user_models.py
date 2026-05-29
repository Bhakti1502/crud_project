from sqlalchemy import Column, Integer, Text, String
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(Text)
    role = Column(Text)
    email = Column(Text)
    password = Column(Text)
    mobile_number = Column(String(15))  # ✅ matches VARCHAR(15)