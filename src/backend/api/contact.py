import re
from datetime import datetime

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field, field_validator
from sqlmodel import select

from ..core.db_config import SessionDep
from ..deps import CurrentUser
from ..models.tables import ContactMessage


class ContactMessageCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: str = Field(min_length=3, max_length=255)
    message: str = Field(min_length=1, max_length=5000)

    @field_validator("name", "email", "message")
    @classmethod
    def strip_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("This field cannot be empty")
        return cleaned

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value):
            raise ValueError("Enter a valid email address")
        return value


class ContactMessageRead(BaseModel):
    id: int
    name: str
    email: str
    message: str
    is_read: bool
    created_at: datetime


class ContactMessageUpdate(BaseModel):
    is_read: bool


router = APIRouter(tags=["Contact"])


@router.post(
    "/contact",
    response_model=ContactMessageRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_contact_message(
    payload: ContactMessageCreate, session: SessionDep
):
    db_message = ContactMessage.model_validate(payload)
    session.add(db_message)
    session.commit()
    session.refresh(db_message)
    return db_message


@router.get("/contact", response_model=list[ContactMessageRead])
async def get_contact_messages(session: SessionDep, _: CurrentUser):
    statement = select(ContactMessage).order_by(
        ContactMessage.created_at.desc()
    )
    return session.exec(statement).all()


@router.patch("/contact/{message_id}", response_model=ContactMessageRead)
async def update_contact_message(
    message_id: int,
    payload: ContactMessageUpdate,
    session: SessionDep,
    _: CurrentUser,
):
    db_message = session.get(ContactMessage, message_id)
    if db_message is None:
        raise HTTPException(
            status_code=404,
            detail=f"Contact message {message_id} not found",
        )

    db_message.is_read = payload.is_read
    session.add(db_message)
    session.commit()
    session.refresh(db_message)
    return db_message


@router.delete("/contact/{message_id}")
async def delete_contact_message(
    message_id: int, session: SessionDep, _: CurrentUser
):
    db_message = session.get(ContactMessage, message_id)
    if db_message is None:
        raise HTTPException(
            status_code=404,
            detail=f"Contact message {message_id} not found",
        )

    session.delete(db_message)
    session.commit()
    return {
        "message": f"Deleted contact message {message_id}",
        "id": message_id,
    }
