from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app import crud
from app.database import get_db
from app.schemas import TelegramWebhook

app = FastAPI()

@app.post("/webhook/telegram")
async def handle_telegram_webhook(
    data: TelegramWebhook,
    db: AsyncSession = Depends(get_db)
):
    email = data.fields.EMAIL[0].VALUE
    phone = data.fields.PHONE[0].VALUE

    client = await crud.get_client_by_email(db, email)
    if client:
        return {"status": "exists", "email": email}

    client = await crud.create_client(db, data)
    return {"status": "created", "email": client.email, "phone": client.phone_number}
