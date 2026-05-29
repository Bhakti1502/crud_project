from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from services.teacher_service import *
from database import get_db
from utils.dependencies import get_current_user , require_roles

router = APIRouter()

@router.get("/teachers")
async def get_teachers(
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(
        select(User).where(User.role == "teacher")
    )

    return result.scalars().all()

@router.get("/students/teacher/{teacher_id}")
async def get_students_by_teacher(teacher_id: int, db: AsyncSession = Depends(get_db)):

    result = await db.execute(
        select(Student).where(Student.teacher_id == teacher_id)
    )

    students = result.scalars().all()

    return students

@router.get("/teacher/stats")
async def get_stats(db: AsyncSession = Depends(get_db)):
    active = await get_active_teachers_db(db)
    total = await get_count_teachers_db(db)

    return {
    "active_teachers": len(active),
    "inactive_teachers": len(total) - len(active),
    "total_teachers": len(total)
}


@router.post("/attendance")
async def mark_attendance(attendance: MarkAttendance, db: AsyncSession = Depends(get_db),  user=Depends(require_roles("admin", "teacher"))):
    record = await mark_attendance_db(db, attendance)

    return {
        "message": "Attendance marked successfully",
        "attendance_id": record.id
    }

@router.put("/attendance/{attendance_id}")
async def update_attendance(attendance_id: int,attendance: UpdateAttendance,db:AsyncSession = Depends(get_db), user = Depends(require_roles("admin","teacher"))):
    record = await update_attendance_db(db, attendance_id, attendance)
    if not record:
        return {"error" : "not updated"}
    return {
        "date" : record.date,
        "status" : record.status
    }

@router.post("/marks/{student_id}")
async def add_marks(marks: AddMarks, student_id: int, db: AsyncSession = Depends(get_db)):
    record = await add_marks_db(db, marks, student_id)

    return {
        "message": "Marks added successfully",
        "marks_id": record.id
    }

@router.put("/marks/{student_id}")
async def update_marks(student_id: int, marks: UpdateMarks, db: AsyncSession = Depends(get_db)):
    record = await update_marks_db(db, student_id, marks)

    if not record:
        return {"error": "Marks record not found"}

    return {
        "message": "Marks updated successfully",
       
    }

@router.get("/marks/student/{student_id}")
async def get_marks_by_student_id(student_id: int, db: AsyncSession = Depends(get_db)):
    records = await get_marks_by_student_id_db(db, student_id)

    if not records:
        return {"error": "No marks records found for this student"}

    return records

