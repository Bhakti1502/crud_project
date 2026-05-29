from pydantic import BaseModel

class AdmissionCreate(BaseModel):

    student_name: str
    parent_name: str

    email: str
    phone: str

    age: int

    class_name: str

    address: str
    previous_school: str

class UpdateAdmissionStatus(BaseModel):
    status: str