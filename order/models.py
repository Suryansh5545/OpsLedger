from datetime import timezone, datetime
from typing import Optional, Dict
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import JSON, Enum as SAEnum
from enum import Enum
from company.models import Company

class Currency(str, Enum):
    INR = "INR"
    USD = "USD"
    EUR = "EUR"

class Status(str, Enum):
    PLANNED = "PLANNED"
    COMPLETE = "COMPLETE"
    IN_PROGRESS = "IN_PROGRESS"
    CANCELLED = "CANCELLED"

class PurchaseOrder(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    po_number: str
    client: Company = Relationship(back_populates="purchase_orders")
    po_date: datetime
    expiry_date: datetime
    currency: Currency = Field(
        default=Currency.INR,
        sa_type=SAEnum(Currency, name="currency_enum")
    )
    gst_rate: float

    status: Status = Field(
        default=Status.PLANNED,
        sa_type=SAEnum(Status, name="status_enum")
    )
    notes: Dict | None = Field(sa_type=JSON, default=None)

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        sa_column_kwargs={"onupdate": datetime.utcnow}
    )