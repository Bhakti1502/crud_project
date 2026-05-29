from fastapi_mail import FastMail, MessageSchema, MessageType
from email_config import conf
from utils.email_templates import admission_email_template


async def send_admission_email(email: str, name: str, status: str):

    html_content = admission_email_template(name, status)

    message = MessageSchema(
        subject=f"Admission {status.title()} - Bright Future School",
        recipients=[email],
        body=html_content,
        subtype=MessageType.html   # ⭐ IMPORTANT CHANGE
    )

    fm = FastMail(conf)
    await fm.send_message(message)