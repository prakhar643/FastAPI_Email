from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schemas import Email
from app.database import get_db
from app.services import sending_email
from app.models import EmailLog


router = APIRouter()


@router.post("/send-email")
async def send_email(
    email: Email,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):

    # Save email request in database
    email_log = EmailLog(
        recipient_email=email.email,
        subject=email.subject,
        message=email.message
    )

    db.add(email_log)

    await db.commit()

    await db.refresh(email_log)


    # Send email in background
    background_tasks.add_task(
        sending_email,
        email,
        email_log.id,
        db
    )


    return {
        "message": "Email request received",
        "id": email_log.id
    }