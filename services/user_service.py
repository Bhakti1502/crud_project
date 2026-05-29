from http.client import HTTPException

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models.attendance_models import Attendance
from models.marks_models import Marks
from models.student_models import Student
from models.student_models import Student
from models.user_models import User
from schemas.user_schema import AddMarks, AddMarks, MarkAttendance, UpdateAttendance, UpdateMarks
from schemas.user_schema import MarkAttendance
from utils.security import verify_password, hash_password
from utils.jwt_handler import create_access_token

# CREATE USER
async def create_user_db(db: AsyncSession, user):
    hashed_password = hash_password(user.password)

    new_user = User(
        username=user.username,
        email=user.email,
        password=hashed_password,  
        role=user.role.lower(),
        mobile_number=user.mobile_number
    )

    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)

    return new_user


# GET USER BY EMAIL (for login)
async def get_user_by_email(db: AsyncSession, email: str):
    result = await db.execute(
        select(User).where(User.email == email)
    )
    return result.scalars().first()


async def login_user(db: AsyncSession, user):
    db_user = await get_user_by_email(db, user.email)

    if not db_user:
        return None

    if not verify_password(user.password, db_user.password):
        return None

    token = create_access_token({
        "user_id": db_user.id,
        "role": db_user.role
    })

    return token, db_user


# GET USER BY ID
async def get_user_by_id_db(db: AsyncSession, user_id: int):
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    return result.scalars().first()


# UPDATE USER
async def update_user_db(db: AsyncSession, user_id: int, user):
    existing = await get_user_by_id_db(db, user_id)

    if not existing:
        return None

    update_data = user.dict(exclude_unset=True, exclude_none=True)

    # ✅ FIX: hash password if present
    if "password" in update_data:
        update_data["password"] = hash_password(update_data["password"])

    for key, value in update_data.items():
        setattr(existing, key, value)

    await db.commit()
    await db.refresh(existing)

    return existing









# from database import get_connection

# def create_user_db(user):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "INSERT INTO users (username, email, password, role, mobile_number) VALUES (%s, %s, %s, %s, %s) RETURNING id;",
#         (user.username, user.email, user.password, user.role, user.mobile_number)
#     )

#     user_id = cur.fetchone()[0]
#     conn.commit()

#     cur.close()
#     conn.close()

#     return user_id

# def get_userdetails_by_id_db(user_id):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute("SELECT id, username, email, role, mobile_number FROM users WHERE id = %s;", (user_id,))
#     user_details = cur.fetchone()

#     cur.close()
#     conn.close()

#     return user_details

# def update_user_db(user_id, user):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute(
#         "UPDATE users SET username=%s, email=%s, password=%s, role=%s, mobile_number=%s WHERE id=%s RETURNING id;",
#         (user.username, user.email, user.password, user.role, user.mobile_number, user_id)
#     )

#     updated = cur.fetchone()

#     conn.commit()
#     cur.close()
#     conn.close()

#     return updated

# def get_user_by_email(email):
#     conn = get_connection()
#     cur = conn.cursor()

#     cur.execute("SELECT id, username, email, role, mobile_number, password FROM users WHERE email = %s;", (email,))
#     user = cur.fetchone()

#     cur.close()
#     conn.close()

#     return user

