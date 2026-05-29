from fastapi import FastAPI
from routes.student import router as student_router
from routes.user import router as user_router
from routes.teacher import router as teacher_router
from routes.inquiry import router as inquiry_router
from routes.admission import router as admission_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

origins = [
    "http://localhost:4200",  
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(student_router)

app.include_router(user_router)

app.include_router(teacher_router)

app.include_router(inquiry_router)

app.include_router(admission_router)