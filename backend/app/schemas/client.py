
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ClientCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=30)
    company: str | None = Field(default=None, max_length=150)
    document: str | None = Field(default=None, max_length=30)
    notes: str | None = Field(default=None, max_length=2000)
    responsible_user_id: str | None = None


class ClientUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=2, max_length=150)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, max_length=30)
    notes: str | None = Field(default=None, max_length=2000)
    responsible_user_id: str | None = None


class ClientResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    email: EmailStr | None = None
    phone: str | None = None
    company: str | None = None
    document: str | None = None
    notes: str | None = None
    owner_id: str
    responsible_user_id: str
    is_active: bool
    created_at: datetime
    updated_at: datetime
