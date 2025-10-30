from pydantic import BaseModel
from typing import Any, Dict, List

class FieldValue(BaseModel):
    VALUE: str
    VALUE_TYPE: str | None = None

class TelegramFields(BaseModel):
    TITLE: str | None = None
    NAME: str | None = None
    EMAIL: List[FieldValue]
    PHONE: List[FieldValue]
    SOURCE_ID: str | None = None
    SOURCE_DESCRIPTION: str | None = None
    COMMENTS: str | None = None
    UF_CRM_TELEGRAM_USERNAME: str | None = None

class TelegramWebhook(BaseModel):
    fields: TelegramFields
