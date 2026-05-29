from pydantic import BaseModel

class TeacherCreate(BaseModel):
    username: str
    email: str
    password: str
    mobile_number: str
    subject: str