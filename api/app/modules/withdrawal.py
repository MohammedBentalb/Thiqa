import uuid

from app.enums.transactionTypeEnum import TransactionTypeEnum
from app.modules.account import Account
from app.modules.transaction import Transaction
from sqlalchemy.orm import Mapped, mapped_column, relationship
import sqlalchemy as sa


class Withdrawal(Transaction):
    __tablename__ = "withdrawals"

    transaction_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("transactions.id"), primary_key=True)
    account_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("accounts.id"), index=True)

    account: Mapped[Account] = relationship()

    __mapper_args__ = {"polymorphic_identity": TransactionTypeEnum.WITHDRAWAL}
