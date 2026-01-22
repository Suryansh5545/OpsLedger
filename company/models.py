from sqlmodel import SQLModel, Field, Relationship
from datetime import timezone, datetime
from order.models import PurchaseOrder

class Company(SQLModel, table=True):
    name: str
    purchase_orders: list[PurchaseOrder] = Relationship(back_populates="client")
    created_at: datetime = Field(
    default_factory=lambda: datetime.now(timezone.utc)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column_kwargs={"onupdate": lambda: datetime.now(timezone.utc)}
    )