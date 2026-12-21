from uuid import UUID
from app.actions.account.changeAccountStatusAction import ChangeAccountStatusAction
from app.actions.account.checkAccountAction import CheckAccountAction
from app.actions.account.checkAccountStatusAction import CheckAccountStatusAction
from app.actions.account.createAccountAction import CreateAccountAction
from app.actions.account.getAccountAction import GetAccountAction
from app.actions.account.listAccountsAction import ListAccountsAction
from app.actions.user.checkRoleAction import CheckRoleAction
from app.actions.user.checkStatusAction import CheckStatusAction
from app.actions.user.getUserAction import GetUserAction
from app.enums.roleTypeEnum import RoleTypeEnum
from app.enums.userStatusEnum import UserStatusEnum
from app.mappers.accountMapper import toAccountPage, toAccountRead
from app.schemas.accountSchemas import AccountCreate, AccountFilters, AccountRead, AccountStatusUpdate
from app.schemas.pageSchemas import Page


class AccountService:
    def __init__(self, getUser: GetUserAction, checkRole: CheckRoleAction, checkStatus: CheckStatusAction,
                 checkAccount: CheckAccountAction, createAccount: CreateAccountAction, listAccounts: ListAccountsAction,
                 getAccount: GetAccountAction, checkAccountStatus: CheckAccountStatusAction,
                 changeAccountStatus: ChangeAccountStatusAction):
        self.getUser = getUser
        self.checkRole = checkRole
        self.checkStatus = checkStatus
        self.checkAccount = checkAccount
        self.createAccount = createAccount
        self.listAccounts = listAccounts
        self.getAccount = getAccount
        self.checkAccountStatus = checkAccountStatus
        self.changeAccountStatus = changeAccountStatus

    def create_account(self, data: AccountCreate) -> AccountRead:
        owner = self.getUser.execute(data.user_id)
        self.checkRole.execute(owner, RoleTypeEnum.CLIENT)
        self.checkStatus.execute(owner, UserStatusEnum.ACTIVE)
        self.checkAccount.execute(owner, data.type)
        return toAccountRead(self.createAccount.execute(owner, data.type))

    def list_accounts(self, filters: AccountFilters) -> Page[AccountRead]:
        accounts, total = self.listAccounts.execute(filters)
        return toAccountPage(accounts, total, filters.page, filters.size)

    def get_account(self, account_id: UUID) -> AccountRead:
        return toAccountRead(self.getAccount.execute(account_id))

    def change_status(self, account_id: UUID, data: AccountStatusUpdate) -> AccountRead:
        account = self.getAccount.execute(account_id)
        self.checkAccountStatus.execute(account, data.status)
        return toAccountRead(self.changeAccountStatus.execute(account, data))
