from app.helpers.status import AccountStatusTransition
from app.enums.accountStatusEnum import AccountStatusEnum
from app.modules.account import Account


class CheckAccountStatusAction:
    def __init__(self, transition: AccountStatusTransition):
        self.transition = transition

    def execute(self, account: Account, status: AccountStatusEnum) -> None:
        self.transition.ensure(account.status, status)
