from datetime import timezone, datetime
from typing import Optional, Dict
from sqlmodel import SQLModel, Field, Relationship
from sqlalchemy import JSON, Enum as SAEnum
from enum import Enum
from company.models import Company
from company.models import Department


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
    po_number: int | None = Field(default=None, primary_key=True, unique=True)
    name: str
    client_id: Company = Relationship(back_populates="purchase_orders")
    po_date: datetime
    expiry_date: datetime | None = Field(nullable=True)
    currency: Currency = Field(
        default=Currency.INR, sa_type=SAEnum(Currency, name="currency_enum")
    )
    gst_rate: float
    status: Status = Field(
        default=Status.PLANNED, sa_type=SAEnum(Status, name="status_enum", index=True)
    )
    deliverables: list["Deliverables"] = Relationship(back_populates="purchase_order")
    amount: float
    additional_information: Dict | None = Field(sa_type=JSON, default=None)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)},
    )


class Deliverables(SQLModel, table=True):
    po_id: PurchaseOrder = Relationship(back_populates="purchase_orders")
    description: str
    department: list[Department] = Relationship(back_populates="work")
    amount: float
