from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    email: str
    age: int

class StudentUpdate(BaseModel):
    name: str
    email: str
    age: int
    active: bool
    teacher_id: int | None = None

class StudentResponse(BaseModel):
    id: int
    name: str
    email: str
    age: int
    active: bool
    teacher_id: int | None = None
class StudentRegister(BaseModel):
    username: str
    email: str
    password: str
    age: int
    mobile_number: str

    class Config:
        from_attributes = True