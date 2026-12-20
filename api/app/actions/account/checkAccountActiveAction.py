from app.enums.accountStatusEnum import AccountStatusEnum
from app.exceptions.account.accountBlockedException import AccountBlockedException
from app.modules.account import Account


class CheckAccountActiveAction:
    def execute(self, account: Account) -> None:
        if account.status != AccountStatusEnum.ACTIVE:
            raise AccountBlockedException(account.id)
