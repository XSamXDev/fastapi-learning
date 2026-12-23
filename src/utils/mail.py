from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import BaseModel, EmailStr
from typing import List

conf = ConnectionConfig(
    MAIL_USERNAME="build.testlab",
    MAIL_PASSWORD="mtvq gfhh kzzf gaoi",
    MAIL_FROM="build.testlab@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_FROM_NAME="DevelopmentTest",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=True,
)

async def send_email(emails: List[str]) :
    html = """<p>Thanks for registration. We will contact you shortly</p> """

    message = MessageSchema(
        subject="Resgitration Confirmation",
        recipients=emails,
        body=html,
        subtype=MessageType.html,
    )

    fm = FastMail(conf)
    await fm.send_message(message)
    print("Email has been sent")