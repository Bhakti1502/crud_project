from models.admission_models import Admission
from sqlalchemy import select
from models.user_models import User
from models.student_models import Student

from utils.security import hash_password

async def create_admission_db(db, data):

    admission = Admission(

        student_name=data.student_name,
        parent_name=data.parent_name,

        email=data.email,
        phone=data.phone,

        age=data.age,

        class_name=data.class_name,

        address=data.address,
        previous_school=data.previous_school
    )

    db.add(admission)

    await db.commit()

    await db.refresh(admission)

    return admission


# GET ALL ADMISSIONS
async def get_all_admissions_db(db):

    result = await db.execute(
        select(Admission)
    )

    return result.scalars().all()

