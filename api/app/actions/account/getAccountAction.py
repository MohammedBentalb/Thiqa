from uuid import UUID
from app.exceptions.account.accountNotFoundException import AccountNotFoundException
from app.modules.account import Account
from app.repository.accountRepository import AccountRepository


class GetAccountAction:
    def __init__(self, accountRepo: AccountRepository):
        self.accountRepo = accountRepo

    def execute(self, account_id: UUID) -> Account:
        account = self.accountRepo.get(account_id)
        if account is None:
            raise AccountNotFoundException(account_id)
        return account
