from app.mappers.accountMapper import toAccountRead
from app.modules.deposit import Deposit
from app.modules.withdrawal import Withdrawal
from app.schemas.transactionSchemas import DepositRead, WithdrawalRead


def toDepositRead(deposit: Deposit) -> DepositRead:
    return DepositRead(id=deposit.id, type=deposit.type, amount=deposit.amount, date=deposit.date, reason=deposit.reason,
                       account=toAccountRead(deposit.account))


def toWithdrawalRead(withdrawal: Withdrawal) -> WithdrawalRead:
    return WithdrawalRead(id=withdrawal.id, type=withdrawal.type, amount=withdrawal.amount, date=withdrawal.date,
                          reason=withdrawal.reason, account=toAccountRead(withdrawal.account))
