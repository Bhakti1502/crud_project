from pydantic import BaseModel

class InquiryCreate(BaseModel):
    name: str
    phone: str
    message: str


class InquiryResponse(BaseModel):
    id: int
    name: str
    phone: str
    message: str

    class Config:
        from_attributes = True