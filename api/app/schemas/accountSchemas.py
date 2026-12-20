from datetime import datetime
from decimal import Decimal
from uuid import UUID
from pydantic import BaseModel, Field
from app.enums.accountStatusEnum import AccountStatusEnum
from app.enums.accountTypeEnum import AccountTypeEnum
from app.schemas.userSchemas import UserRead


class AccountCreate(BaseModel):
    user_id: UUID
    type: AccountTypeEnum


class AccountRead(BaseModel):
    id: UUID
    account_number: str
    balance: Decimal
    type: AccountTypeEnum
    status: AccountStatusEnum
    opened_at: datetime
    user: UserRead


class AccountFilters(BaseModel):
    page: int = Field(default=1, ge=1)
    size: int = Field(default=20, ge=1, le=100)
    q: str | None = None
    type: AccountTypeEnum | None = None
    status: AccountStatusEnum | None = None
    user_id: UUID | None = None
    sort: str = '-opened_at'


class AccountStatusUpdate(BaseModel):
    status: AccountStatusEnum
