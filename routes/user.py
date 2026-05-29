from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from schemas.student_schema import StudentRegister
from schemas.teacher_schema import TeacherCreate
from schemas.user_schema import UpdateMarks, UserCreate, UserLogin, UserUpdate
from services.student_service import create_student_with_user
from services.teacher_service import create_teacher_with_user
from services.user_service import *
from database import get_db
from utils.dependencies import get_current_user, require_roles
from utils.security import verify_password
from utils.jwt_handler import create_access_token

router = APIRouter()

# REGISTER
@router.post("/users")
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    new_user = await create_user_db(db, user)

    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "role": new_user.role,
        "mobile_number": new_user.mobile_number
    }

@router.post("/students/register")
async def register_student(data: StudentRegister, db: AsyncSession = Depends(get_db)):

    student = await create_student_with_user(db, data)

    return {
        "message": "Student registered successfully",
        "student_id": student.id,
        "user_id": student.user_id
    }

@router.post("/teachers/register")
async def register_teacher(
    teacher: TeacherCreate,
    db: AsyncSession = Depends(get_db)
):
    return await create_teacher_with_user(db, teacher)

# LOGIN
@router.post("/login")
async def login(user: UserLogin, db: AsyncSession = Depends(get_db)):
    result = await login_user(db, user)

    if not result:
        return {"error": "Invalid email or password"}

    token, db_user = result

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": db_user.id,
            "role": db_user.role
        }
    }


# GET USER
@router.get("/users/{user_id}")
async def get_user(user_id: int, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    user = await get_user_by_id_db(db, user_id)

    if not user:
        return {"error": "User not found"}

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role,
        "mobile_number": user.mobile_number
    }


# UPDATE USER
@router.put("/users/{user_id}")
async def update_user(user_id: int, user: UserUpdate, db: AsyncSession = Depends(get_db), current_user=Depends(get_current_user)):
    updated = await update_user_db(db, user_id, user)

    if not updated:
        return {"error": "User not found"}

    return {
        "id": updated.id,
        "username": updated.username,
        "email": updated.email,
        "role": updated.role,
        "mobile_number": updated.mobile_number
    }


# from fastapi import APIRouter
# from models import UserCreate, UserLogin
# from services.user_service import * 

# router = APIRouter()

# @router.post("/users")
# def create_user(user: UserCreate):
#     user_id = create_user_db(user)

#     return {
#         "id": user_id,
#         "username": user.username,
#         "email": user.email,
#         "role": user.role,
#         "mobile_number": user.mobile_number
#     }
    
# @router.post("/login")
# def login(user: UserLogin):
#     email = user.email
#     password = user.password

#     db_user = get_user_by_email(email)

#     if not db_user:
#         return {"error": "User not found"}

#     if db_user[5] != password:   # adjust index based on your table
#         return {"error": "Invalid password"}

#     return {
        
#             "id": db_user[0],
#             "role": db_user[3],
            
#         }
    

# @router.get("/users/{user_id}")
# def get_user_details_by_id(user_id: int):
#     user_details = get_userdetails_by_id_db(user_id)

#     if not user_details:
#         return {"error": "User not found"}

#     return {
#         "id": user_details[0],
#         "username": user_details[1],
#         "email": user_details[2],
#         "role": user_details[3],
#         "mobile_number": user_details[4]
#     }

# @router.put("/users/{user_id}")
# def update_user(user_id: int, user: UserCreate):
#     updated = update_user_db(user_id, user)

#     if not updated:
#         return {"error": "User not found or update failed"}

#     return {
#         "id": updated[0],
#         "username": user.username,
#         "email": user.email,
#         "role": user.role,
#         "mobile_number": user.mobile_number
#     }
