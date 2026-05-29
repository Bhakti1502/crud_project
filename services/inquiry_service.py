from sqlalchemy.ext.asyncio import AsyncSession
from models.inquiry_models import Inquiry
from sqlalchemy import select

# CREATE inquiry
async def create_inquiry_db(db: AsyncSession, data):
    new_inquiry = Inquiry(**data.model_dump())

    db.add(new_inquiry)
    await db.commit()
    await db.refresh(new_inquiry)

    return new_inquiry


# GET all inquiries (for admin)
async def get_inquiries_db(db: AsyncSession):
    result = await db.execute(select(Inquiry))
    return result.scalars().all()