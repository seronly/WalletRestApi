from datetime import datetime
from decimal import Decimal
from enum import StrEnum
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class WalletOperationType(StrEnum):
    DEPOSIT = "DEPOSIT"
    WITHDRAW = "WITHDRAW"


class WalletBase(BaseModel):
    id: UUID


class WalletCreateResponse(WalletBase):
    created_at: datetime = Field(default_factory=datetime.now)
    model_config = ConfigDict(from_attributes=True)

class WalletBalance(WalletBase):
    balance: Decimal = Field(ge=0, max_digits=18, decimal_places=2)
    model_config = ConfigDict(from_attributes=True)

class WalletOperationRequest(BaseModel):
    operation_type: WalletOperationType
    amount: Decimal = Field(ge=0, max_digits=18, decimal_places=2)
