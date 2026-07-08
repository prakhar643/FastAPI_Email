import smtplib
from email.message import EmailMessage

from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import Email
from app.config import EMAIL, EMAIL_PASSWORD
from app.models import EmailLog


async def sending_email(
    email: Email,
    email_id: int,
    db: AsyncSession
):

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        server.login(
            EMAIL,
            EMAIL_PASSWORD
        )


        msg = EmailMessage()

        msg["From"] = EMAIL
        msg["To"] = email.email
        msg["Subject"] = email.subject

        msg.set_content(email.message)


        server.send_message(msg)

        server.quit()


        # Update status to Sent
        email_log = await db.get(
            EmailLog,
            email_id
        )

        email_log.status = "Sent"

        await db.commit()


        print("Email sent successfully")


    except Exception as e:

        # Update status to Failed
        email_log = await db.get(
            EmailLog,
            email_id
        )

        email_log.status = "Failed"

        await db.commit()


        print("Email failed:", e)