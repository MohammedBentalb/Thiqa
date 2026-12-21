from  datetime import datetime
from decimal import Decimal
import uuid 

from app.enums.accountStatusEnum import AccountStatusEnum
from app.enums.accountTypeEnum import AccountTypeEnum
from app.modules.user import User
from app.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
import sqlalchemy as sa


class Account(Base):
    __tablename__ = "accounts"
    __table_args__ = (
        sa.UniqueConstraint("user_id", "type", name="uq_account_user_type"),
        sa.CheckConstraint("balance >= 0", name="ck_account_balance_positive"),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid7)
    account_number: Mapped[str] = mapped_column(sa.String(24), unique=True, index=True)
    balance: Mapped[Decimal] = mapped_column(sa.Numeric(18, 2), default=Decimal("0.00"))
    type: Mapped[AccountTypeEnum] = mapped_column(sa.Enum(AccountTypeEnum, name="account_type"))
    status: Mapped[AccountStatusEnum] = mapped_column(
        sa.Enum(AccountStatusEnum, name="account_status"), default=AccountStatusEnum.ACTIVE
    )
    opened_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True), server_default=sa.func.now())
    user_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("users.id"), index=True)

    user: Mapped[User] = relationship(lazy='joined')