from datetime import datetime
from decimal import Decimal
from uuid import UUID
from pydantic import BaseModel, Field
from app.enums.transactionTypeEnum import TransactionTypeEnum
from app.schemas.accountSchemas import AccountRead


class DepositCreate(BaseModel):
    account_id: UUID
    amount: Decimal = Field(gt=0, max_digits=18, decimal_places=2)
    reason: str | None = Field(default=None, max_length=255)


class TransactionRead(BaseModel):
    id: UUID
    type: TransactionTypeEnum
    amount: Decimal
    date: datetime
    reason: str | None


class DepositRead(TransactionRead):
    account: AccountRead


class WithdrawalCreate(BaseModel):
    account_id: UUID
    amount: Decimal = Field(gt=0, max_digits=18, decimal_places=2)
    reason: str | None = Field(default=None, max_length=255)


class WithdrawalRead(TransactionRead):
    account: AccountRead
