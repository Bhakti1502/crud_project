from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from models.attendance_models import Attendance
from models.marks_models import Marks
from models.student_models import Student
from models.teacher_models import *
from models.user_models import User
from schemas.user_schema import AddMarks, MarkAttendance, UpdateAttendance, UpdateMarks
from utils.security import hash_password

from models.teacher_models import Teacher


async def create_teacher_with_user(db: AsyncSession, data):

    # Create user
    new_user = User(
        username=data.username,
        email=data.email,
        password=hash_password(data.password),
        role="teacher",
        mobile_number=data.mobile_number
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    # Create teacher profile
    new_teacher = Teacher(
        user_id=new_user.id,
        full_name=data.username,
        subject=data.subject
    )

    db.add(new_teacher)
    await db.commit()
    await db.refresh(new_teacher)

    return new_teacher

async def get_count_teachers_db(db: AsyncSession):
    result = await db.execute(
        select(User).where(User.role == "teacher")
    )
    return result.scalars().all()

async def get_active_teachers_db(db: AsyncSession):
    result = await db.execute(
        select(Teacher).where(Teacher.active == True)
    )
    return result.scalars().all()

# mark attedance
async def mark_attendance_db(db: AsyncSession, data: MarkAttendance):
    record = Attendance(**data.dict())
    db.add(record)
    await db.commit()
    return record

#check attendance
async def check_attendance_db(db: AsyncSession, student_id: int):
    result = await db.execute(
        select(Attendance).where(Attendance.student_id == student_id)
    )
    return result.scalars().all()

#update attendance
async def update_attendance_db(db: AsyncSession, attendance_id: int, data: UpdateAttendance):
    result = await db.execute(
        select(Attendance).where(Attendance.id == attendance_id)
    )
    record = result.scalars().first()

    if not record:
        return None

    record.date = data.date
    record.status = data.status

    await db.commit()
    await db.refresh(record)

    return record

#Add marks
async def add_marks_db(db: AsyncSession, data: AddMarks, student_id: int):
    student = await db.execute(select(Student).where(Student.id == student_id))
    student = student.scalars().first()
    if not student:
        return None
    record = Marks(
        student_id=student_id,
        subject_id=data.subject_id,
        marks=data.marks,
        exam_type=data.exam_type,
        created_at=data.created_at
    )
    db.add(record)
    await db.commit()
    await db.refresh(record)
    return record

#get marks by student id
async def get_marks_by_student_id_db(db: AsyncSession, student_id: int):
    result = await db.execute(
        select(Marks).where(Marks.student_id == student_id)
    )
    return result.scalars().all()

#update marks
async def update_marks_db(db: AsyncSession, student_id: int, data: UpdateMarks):

    result = await db.execute(
        select(Marks).where(
            Marks.student_id == student_id,
            Marks.subject_id == data.subject_id,
            Marks.exam_type == data.exam_type
        )
    )

    record = result.scalars().first()

    # ❌ If record NOT found → error
    if not record:
        return None

    # ✅ Only update marks (NOT subject_id)
    record.marks = data.marks
    record.created_at = data.created_at

    await db.commit()
    await db.refresh(record)

    return record



