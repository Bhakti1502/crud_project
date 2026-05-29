from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.student_schema import StudentCreate, StudentUpdate
from services.student_service import *
from database import get_db
from services.teacher_service import check_attendance_db
from utils.dependencies import get_current_user , require_roles

router = APIRouter()

@router.get("/students/stats")
async def get_stats(db: AsyncSession = Depends(get_db), user=Depends(require_roles("admin", "teacher"))):
    active = await count_active_students_db(db)
    total = await count_total_students_db(db)

    return {
        "active_students": active,
        "inactive_students": total - active,
        "total_students": total
    }

@router.get("/students/name")
async def search_students(name: str, db: AsyncSession = Depends(get_db), user=Depends(require_roles("admin", "teacher"))):
    return await student_by_username_db(db, name)

@router.post("/students")
async def create_student(student: StudentCreate, db: AsyncSession = Depends(get_db), user=Depends(require_roles("admin", "teacher"))):
    return await create_student_db(db, student)


@router.get("/students")
async def get_students(db: AsyncSession = Depends(get_db), user=Depends(require_roles("admin", "teacher"))):
    return await get_students_db(db)


@router.get("/students/{student_id}")
async def get_student(student_id: int, db: AsyncSession = Depends(get_db), user=Depends(require_roles("admin", "teacher"))):
    student = await get_student_db(db, student_id)

    if not student:
        return {"error": "Student not found"}

    return student


@router.put("/students/{student_id}")
async def update_student(student_id: int, student: StudentUpdate, db: AsyncSession = Depends(get_db), user=Depends(require_roles("admin", "teacher"))):
    updated = await update_student_db(db, student_id, student)

    if not updated:
        return {"error": "Student not found"}

    return {"message": "Updated successfully"}


@router.delete("/students/{student_id}")
async def delete_student(student_id: int, db: AsyncSession = Depends(get_db), user=Depends(require_roles("admin", "teacher"))):
    deleted = await delete_student_db(db, student_id)

    if not deleted:
        return {"error": "Student not found"}

    return {"message": "Deleted successfully"}

@router.get("/students/attendance/{student_id}")
async def check_attendance(student_id: int, db: AsyncSession = Depends(get_db), user=Depends(require_roles("student", "admin", "teacher"))):
    records = await check_attendance_db(db, student_id)

    if not records:
        return {"error": "No attendance records found for this student"}

    return records







# from fastapi import APIRouter
# from models import StudentCreate, StudentUpdate
# from services.student_service import *

# router = APIRouter()

# @router.get("/students/name")
# def get_student_name(name: str):
#     rows = student_by_username_db(name)

#     if not rows:
#         return []

#     students = []
#     for row in rows:
#         students.append({
#             "id": row[0],
#             "name": row[1],
#             "email": row[2],
#             "age": row[3],
#             "active": row[4]
#         })

#     return students

# @router.get("/students/stats")
# def get_student_stats():
#     active_count = count_activate_students_db()
#     inactive_count = count_total_students_db() - active_count
#     total_count = count_total_students_db()

#     stats = {
#         "active_students": active_count,
#         "inactive_students": inactive_count,
#         "total_students": total_count
#     }

#     return stats

# @router.post("/students")
# def create_student(student: StudentCreate):
#     student_id = create_student_db(student)

#     return {
#         "id": student_id,
#         "name": student.name,
#         "email": student.email,
#         "age": student.age
#     }

# @router.get("/students")
# def get_students():
#     rows = get_students_db()

#     students = []
#     for row in rows:
#         students.append({
#             "id": row[0],
#             "name": row[1],
#             "email": row[2],
#             "age": row[3],
#             "active": row[4]
#         })

#     return students

# @router.get("/students/{student_id}")
# def get_student(student_id: int):
#     row = get_student_db(student_id)

#     if not row:
#         return {"error": "Student not found"}

#     return {
#         "id": row[0],
#         "name": row[1],
#         "email": row[2],
#         "age": row[3],
#         "active": row[4]
#     }

# @router.put("/students/{student_id}")
# def update_student(student_id: int, student: StudentUpdate):
#     updated = update_student_db(student_id, student)

#     if not updated:
#         return {"error": "Student not found"}

#     return {"message": "Updated successfully"}

# @router.delete("/students/{student_id}")
# def delete_student(student_id: int):
#     deleted = delete_student_db(student_id)

#     if not deleted:
#         return {"error": "Student not found"}

#     return {"message": "Deleted successfully"}

# @router.get("/students/name")
# def get_student_name():
#     name = student_by_username_db()

#     if not name:
#         return {"error": "student not found"}

#     return name

