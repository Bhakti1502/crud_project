from fastapi_mail import ConnectionConfig

conf = ConnectionConfig(
    MAIL_USERNAME="brightfuture.school.admin@gmail.com",
    MAIL_PASSWORD="ntai tccw jsap dwmq",
    MAIL_FROM="brightfuture.school.admin@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True
)