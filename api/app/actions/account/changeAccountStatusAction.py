from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.modules.account import Account
from app.schemas.accountSchemas import AccountStatusUpdate


class ChangeAccountStatusAction:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    @transactional
    def execute(self, account: Account, data: AccountStatusUpdate) -> Account:
        account.status = data.status
        return account
