from datetime import datetime
from decimal import Decimal
from uuid import UUID
from sqlalchemy import func, select
from app.modules.transaction import Transaction
from app.modules.withdrawal import Withdrawal
from app.repository.baseRepository import BaseRepository


class TransactionRepository(BaseRepository[Transaction]):
    model = Transaction

    def sum_withdrawals_since(self, account_id: UUID, since: datetime) -> Decimal:
        query = select(func.coalesce(func.sum(Withdrawal.amount), 0)).where(Withdrawal.account_id == account_id, Withdrawal.date >= since)
        return self.session.scalar(query)
