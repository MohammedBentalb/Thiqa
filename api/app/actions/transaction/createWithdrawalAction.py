from decimal import Decimal
from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.modules.account import Account
from app.modules.withdrawal import Withdrawal
from app.repository.transactionRepository import TransactionRepository


class CreateWithdrawalAction:
    def __init__(self, uow: UnitOfWork, transactionRepo: TransactionRepository):
        self.uow = uow
        self.transactionRepo = transactionRepo

    @transactional
    def execute(self, account: Account, amount: Decimal, reason: str | None) -> Withdrawal:
        account.balance -= amount
        withdrawal = Withdrawal(account=account, amount=amount, reason=reason)
        self.transactionRepo.add(withdrawal)
        return withdrawal
