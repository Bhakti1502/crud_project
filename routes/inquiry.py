from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database import get_db
from schemas.inquiry_schemas import InquiryCreate
from services.inquiry_service import create_inquiry_db, get_inquiries_db

router = APIRouter(
    prefix="/inquiries",
    tags=["Inquiries"]
)


# PUBLIC API (no auth needed)
@router.post("/create")
async def create_inquiry(data: InquiryCreate, db: AsyncSession = Depends(get_db)):
    return await create_inquiry_db(db, data)


# ADMIN API (later you can add role protection)
@router.get("/inquiries")
async def get_all_inquiries(db: AsyncSession = Depends(get_db)):
    return await get_inquiries_db(db)