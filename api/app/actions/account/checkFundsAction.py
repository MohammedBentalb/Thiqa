from decimal import Decimal
from app.exceptions.transaction.insufficientFundsException import InsufficientFundsException
from app.modules.account import Account


class CheckFundsAction:
    def execute(self, account: Account, amount: Decimal) -> None:
        if amount > account.balance:
            raise InsufficientFundsException(account.balance, amount)
