from app.enums.accountTypeEnum import AccountTypeEnum
from app.exceptions.account.accountAlreadyExistsException import AccountAlreadyExistsException
from app.modules.user import User
from app.repository.accountRepository import AccountRepository


class CheckAccountAction:
    def __init__(self, accountRepo: AccountRepository):
        self.accountRepo = accountRepo

    def execute(self, owner: User, type: AccountTypeEnum) -> None:
        if self.accountRepo.get_by_user_and_type(owner.id, type) is not None:
            raise AccountAlreadyExistsException(type.value)
