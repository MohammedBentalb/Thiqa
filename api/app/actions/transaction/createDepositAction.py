from decimal import Decimal
from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.modules.account import Account
from app.modules.deposit import Deposit
from app.repository.transactionRepository import TransactionRepository


class CreateDepositAction:
    def __init__(self, uow: UnitOfWork, transactionRepo: TransactionRepository):
        self.uow = uow
        self.transactionRepo = transactionRepo

    @transactional
    def execute(self, account: Account, amount: Decimal, reason: str | None) -> Deposit:
        account.balance += amount
        deposit = Deposit(account=account, amount=amount, reason=reason)
        self.transactionRepo.add(deposit)
        return deposit
