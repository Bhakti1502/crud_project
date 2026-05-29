from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from models.admission_models import Admission
from schemas.admission_schema import UpdateAdmissionStatus
from database import get_db
from schemas.admission_schema import AdmissionCreate
from services.admission_service import create_admission_db, get_all_admissions_db
from services.email_service import send_admission_email

router = APIRouter(prefix="/admissions", tags=["Admissions"])


@router.post("/create")
async def create_admission(
    admission: AdmissionCreate,
    db: AsyncSession = Depends(get_db)
):

    return await create_admission_db(
        db,
        admission
    )

@router.get("/all")
async def get_all_admissions(
    db: AsyncSession = Depends(get_db)
):

    return await get_all_admissions_db(db)


@router.put("/{id}/status")
async def update_status(id: int, payload: dict, db: AsyncSession = Depends(get_db)):

    status = payload.get("status")

    result = await db.execute(select(Admission).where(Admission.id == id))
    admission = result.scalars().first()

    if not admission:
        return {"error": "Not found"}

    admission.status = status
    await db.commit()

    await send_admission_email(
        email=admission.email,
        name=admission.student_name,
        status=status
    )

    return {"message": f"Admission {status}"}