from app.actions.account.checkAccountActiveAction import CheckAccountActiveAction
from app.actions.account.getAccountForUpdateAction import GetAccountForUpdateAction
from app.actions.transaction.createDepositAction import CreateDepositAction
from app.actions.user.checkStatusAction import CheckStatusAction
from app.enums.userStatusEnum import UserStatusEnum
from app.mappers.transactionMapper import toDepositRead
from app.schemas.transactionSchemas import DepositCreate, DepositRead


class TransactionService:
    def __init__(self, getAccount: GetAccountForUpdateAction, checkAccountActive: CheckAccountActiveAction,
                 checkStatus: CheckStatusAction, createDeposit: CreateDepositAction):
        self.getAccount = getAccount
        self.checkAccountActive = checkAccountActive
        self.checkStatus = checkStatus
        self.createDeposit = createDeposit

    def create_deposit(self, data: DepositCreate) -> DepositRead:
        account = self.getAccount.execute(data.account_id)
        self.checkAccountActive.execute(account)
        self.checkStatus.execute(account.user, UserStatusEnum.ACTIVE)
        return toDepositRead(self.createDeposit.execute(account, data.amount, data.reason))
