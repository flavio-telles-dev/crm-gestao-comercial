
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


OpportunityStage = Literal[
    "prospecting",
    "qualification",
    "proposal",
    "negotiation",
    "won",
    "lost",
]


class OpportunityCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)

    client_id: str

    responsible_user_id: str | None = None

    description: str | None = Field(
        default=None,
        max_length=2000,
    )

    value: float = Field(ge=0)

    stage: OpportunityStage = "prospecting"

    expected_close_date: datetime | None = None


class OpportunityUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=150,
    )

    client_id: str | None = None

    responsible_user_id: str | None = None

    description: str | None = Field(
        default=None,
        max_length=2000,
    )

    value: float | None = Field(
        default=None,
        ge=0,
    )

    stage: OpportunityStage | None = None

    expected_close_date: datetime | None = None


class OpportunityResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    client_id: str
    responsible_user_id: str
    description: str | None
    value: float
    stage: OpportunityStage
    expected_close_date: datetime | None
    owner_id: str
    created_at: datetime
    updated_at: datetime
