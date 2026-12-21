from app.modules.account import Account
from app.repository.accountRepository import AccountRepository
from app.schemas.accountSchemas import AccountFilters


class ListAccountsAction:
    def __init__(self, accountRepo: AccountRepository):
        self.accountRepo = accountRepo

    def execute(self, filters: AccountFilters) -> tuple[list[Account], int]:
        return self.accountRepo.search(
            filters.q, filters.type, filters.status, filters.user_id, filters.sort,filters.size, (filters.page - 1) * filters.size)
