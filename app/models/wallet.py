import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import UUID, DateTime, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column

from app.core.db import BaseModel


class Wallet(BaseModel):
    __tablename__ = "wallet"

    id: Mapped[uuid.UUID] = mapped_column(UUID(), primary_key=True, default=uuid.uuid4)
    balance: Mapped[Decimal] = mapped_column(
        Numeric(18, 2), nullable=False, default=Decimal(0)
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False
    )
