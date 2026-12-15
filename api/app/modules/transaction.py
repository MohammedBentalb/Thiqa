from datetime import datetime
from decimal import Decimal
import uuid

from app.core.database import Base
from app.enums.transactionTypeEnum import TransactionTypeEnum
from sqlalchemy.orm import Mapped, mapped_column
import sqlalchemy as sa


class Transaction(Base):
    __tablename__ = "transactions"
    __table_args__ = (
        sa.CheckConstraint("amount > 0", name="ck_transaction_amount_positive"),
    )

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid7)
    type: Mapped[TransactionTypeEnum] = mapped_column(sa.Enum(TransactionTypeEnum, name="transaction_type"))
    amount: Mapped[Decimal] = mapped_column(sa.Numeric(18, 2))
    date: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True), server_default=sa.func.now(), index=True)
    reason: Mapped[str | None] = mapped_column(sa.String(255))

    __mapper_args__ = {"polymorphic_on": "type"}