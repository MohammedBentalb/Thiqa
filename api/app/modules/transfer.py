import uuid

from app.enums.transactionTypeEnum import TransactionTypeEnum
from app.modules.account import Account
from app.modules.transaction import Transaction
from sqlalchemy.orm import Mapped, mapped_column, relationship
import sqlalchemy as sa


class Transfer(Transaction):
    __tablename__ = "transfers"
    __table_args__ = (
        sa.CheckConstraint("source_account_id <> destination_account_id", name="ck_transfer_distinct_accounts"),
    )

    transaction_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("transactions.id"), primary_key=True)
    source_account_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("accounts.id"), index=True)
    destination_account_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("accounts.id"), index=True)

    source_account: Mapped[Account] = relationship(foreign_keys=[source_account_id])
    destination_account: Mapped[Account] = relationship(foreign_keys=[destination_account_id])

    __mapper_args__ = {"polymorphic_identity": TransactionTypeEnum.TRANSFER}
