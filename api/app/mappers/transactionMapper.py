from app.mappers.accountMapper import toAccountRead
from app.modules.deposit import Deposit
from app.schemas.transactionSchemas import DepositRead


def toDepositRead(deposit: Deposit) -> DepositRead:
    return DepositRead(id=deposit.id, type=deposit.type, amount=deposit.amount, date=deposit.date, reason=deposit.reason,
                       account=toAccountRead(deposit.account))
