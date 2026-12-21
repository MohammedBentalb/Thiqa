from datetime import datetime, timezone
from decimal import Decimal
from app.helpers.limits import WithdrawalLimits
from app.exceptions.transaction.limitExceededException import LimitExceededException
from app.modules.account import Account
from app.repository.transactionRepository import TransactionRepository


class CheckWithdrawalLimitsAction:
    def __init__(self, transactionRepo: TransactionRepository, limits: WithdrawalLimits):
        self.transactionRepo = transactionRepo
        self.limits = limits

    def execute(self, account: Account, amount: Decimal) -> None:
        limit = self.limits.of(account.type)
        if amount > limit.per_operation:
            raise LimitExceededException(limit.per_operation, 'per-operation')
        start = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
        withdrawn = self.transactionRepo.sum_withdrawals_since(account.id, start)
        if withdrawn + amount > limit.per_day:
            raise LimitExceededException(limit.per_day, 'daily')
