from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from models.student_models import *
from models.user_models import User
from utils.security import hash_password


# CREATE
async def create_student_db(db: AsyncSession, student):
    new_student = Student(**student.model_dump())

    db.add(new_student)
    await db.commit()
    await db.refresh(new_student)

    return new_student


async def create_student_with_user(db: AsyncSession, data):

    # 1️⃣ Create user
    new_user = User(
        username=data.username,
        email=data.email,
        password=hash_password(data.password),
        role="student", 
        mobile_number=data.mobile_number
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    # 2️⃣ Create student (linked)
    new_student = Student(
        name=data.username,
        email=data.email,
        age=data.age,
        user_id=new_user.id   # ✅ mapping
    )

    db.add(new_student)
    await db.commit()
    await db.refresh(new_student)

    return new_student


# GET ALL

async def get_students_db(db: AsyncSession):

    result = await db.execute(select(Student))

    students = result.scalars().all()

    response = []

    for student in students:

        teacher = None

        # CHECK IF TEACHER ASSIGNED
        if student.teacher_id:

            teacher_result = await db.execute(
                select(User).where(User.id == student.teacher_id)
            )

            teacher = teacher_result.scalars().first()

        response.append({

            "id": student.id,

            "name": student.name,

            "email": student.email,

            "age": student.age,

            "active": student.active,

            "teacher_id": student.teacher_id,

            "teacher_name":
                teacher.username if teacher else None

        })

    return response


# GET ONE
async def get_student_db(db: AsyncSession, student_id: int):
    result = await db.execute(
        select(Student).where(Student.id == student_id)
    )
    return result.scalars().first()


# UPDATE
async def update_student_db(db: AsyncSession, student_id: int, student):

    existing = await get_student_db(db, student_id)

    if not existing:
        return None

    existing.name = student.name
    existing.email = student.email
    existing.age = student.age
    existing.active = student.active

    # ✅ ADD THIS LINE
    if hasattr(student, "teacher_id"):
        existing.teacher_id = student.teacher_id

    await db.commit()
    await db.refresh(existing)

    return existing

# DELETE
async def delete_student_db(db: AsyncSession, student_id: int):
    student = await get_student_db(db, student_id)

    if not student:
        return None

    await db.delete(student)
    await db.commit()

    return True


# COUNT ACTIVE
async def count_active_students_db(db: AsyncSession):
    result = await db.execute(
        select(func.count()).where(Student.active == True)
    )
    return result.scalar()


# COUNT TOTAL
async def count_total_students_db(db: AsyncSession):
    result = await db.execute(select(func.count(Student.id)))
    return result.scalar()


# SEARCH
async def student_by_username_db(db: AsyncSession, name: str):

    result = await db.execute(
        select(Student).where(Student.name.ilike(f"%{name}%"))
    )

    students = result.scalars().all()

    response = []

    for student in students:

        teacher = None

        if student.teacher_id:

            teacher_result = await db.execute(
                select(User).where(User.id == student.teacher_id)
            )

            teacher = teacher_result.scalars().first()

        response.append({

            "id": student.id,
            "name": student.name,
            "email": student.email,
            "age": student.age,
            "active": student.active,
            "teacher_id": student.teacher_id,

            "teacher_name":
                teacher.username if teacher else None

        })

    return response

# from database import get_connection

# def create_student_db(student):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "INSERT INTO students (name, email, age) VALUES (%s, %s, %s) RETURNING id;",
#         (student.name, student.email, student.age)
#     )

#     student_id = cur.fetchone()[0]
#     conn.commit()

#     cur.close()
#     conn.close()

#     return student_id

# def get_students_db():
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute("SELECT id, name, email, age, active FROM students;")
#     rows = cur.fetchall()

#     cur.close()
#     conn.close()

#     return rows


# def get_student_db(student_id):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "SELECT id, name, email, age, active FROM students WHERE id=%s;",
#         (student_id,)
#     )

#     row = cur.fetchone()

#     cur.close()
#     conn.close()

#     return row


# def update_student_db(student_id, student):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "UPDATE students SET name=%s, email=%s, age=%s, active=%s WHERE id=%s RETURNING id;",
#         (student.name, student.email, student.age, student.active, student_id)
#     )

#     updated = cur.fetchone()
#     conn.commit()

#     cur.close()
#     conn.close()

#     return updated


# def delete_student_db(student_id):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "DELETE FROM students WHERE id=%s RETURNING id;",
#         (student_id,)
#     )
#     conn.commit()

#     cur.close()
#     conn.close()

#     return {"deleted": True}

# def count_activate_students_db():
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "SELECT COUNT(*) FROM students WHERE active=true;"
#     )

#     count = cur.fetchone()[0]

#     cur.close()
#     conn.close()

#     return count

# def count_total_students_db():
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "SELECT COUNT(*) FROM students;"
#     )

#     count = cur.fetchone()[0]

#     cur.close()
#     conn.close()

#     return count

# # def student_by_username_db():
# #     conn = get_connection()
# #     cur = conn.cursor()

# #     cur.execute(
# #         "select name from students where name like '$%s';"
# #     )

# #     name = cur.fetchone()[1]
# #     cur.close()
# #     conn.close()

# #     return name

# def student_by_username_db(name):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "SELECT * FROM students WHERE name ILIKE %s",
#         (f"%{name}%",)
#     )

#     rows = cur.fetchall()

#     cur.close()
#     conn.close()

#     return rows

