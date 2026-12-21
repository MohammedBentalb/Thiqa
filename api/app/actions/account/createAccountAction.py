from app.helpers.accountNumber import AccountNumberGenerator
from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.enums.accountTypeEnum import AccountTypeEnum
from app.modules.account import Account
from app.modules.user import User
from app.repository.accountRepository import AccountRepository


class CreateAccountAction:
    def __init__(self, uow: UnitOfWork, accountRepo: AccountRepository, numberGenerator: AccountNumberGenerator):
        self.uow = uow
        self.accountRepo = accountRepo
        self.numberGenerator = numberGenerator

    @transactional
    def execute(self, owner: User, type: AccountTypeEnum) -> Account:
        number = self.numberGenerator.generate()
        while self.accountRepo.get_by_number(number) is not None:
            number = self.numberGenerator.generate()
        account = Account(account_number=number, type=type, user=owner)
        self.accountRepo.add(account)
        return account
