from decimal import Decimal
from uuid import UUID
from app.actions.account.checkAccountActiveAction import CheckAccountActiveAction
from app.actions.account.checkFundsAction import CheckFundsAction
from app.actions.account.getAccountForUpdateAction import GetAccountForUpdateAction
from app.actions.transaction.checkWithdrawalLimitsAction import CheckWithdrawalLimitsAction
from app.actions.transaction.createDepositAction import CreateDepositAction
from app.actions.transaction.createWithdrawalAction import CreateWithdrawalAction
from app.actions.user.checkStatusAction import CheckStatusAction
from app.enums.userStatusEnum import UserStatusEnum
from app.mappers.transactionMapper import toDepositRead, toWithdrawalRead
from app.modules.account import Account
from app.schemas.transactionSchemas import DepositCreate, DepositRead, WithdrawalCreate, WithdrawalRead


class TransactionService:
    def __init__(self, getAccount: GetAccountForUpdateAction, checkAccountActive: CheckAccountActiveAction,
                 checkStatus: CheckStatusAction, checkFunds: CheckFundsAction,
                 checkWithdrawalLimits: CheckWithdrawalLimitsAction, createDeposit: CreateDepositAction,
                 createWithdrawal: CreateWithdrawalAction):
        self.getAccount = getAccount
        self.checkAccountActive = checkAccountActive
        self.checkStatus = checkStatus
        self.checkFunds = checkFunds
        self.checkWithdrawalLimits = checkWithdrawalLimits
        self.createDeposit = createDeposit
        self.createWithdrawal = createWithdrawal

    def load_operable_account(self, account_id: UUID) -> Account:
        account = self.getAccount.execute(account_id)
        self.checkAccountActive.execute(account)
        self.checkStatus.execute(account.user, UserStatusEnum.ACTIVE)
        return account

    def create_deposit(self, data: DepositCreate) -> DepositRead:
        account = self.load_operable_account(data.account_id)
        return toDepositRead(self.createDeposit.execute(account, data.amount, data.reason))

    def create_withdrawal(self, data: WithdrawalCreate) -> WithdrawalRead:
        account = self.load_operable_account(data.account_id)
        self.checkWithdrawalLimits.execute(account, data.amount)
        self.checkFunds.execute(account, data.amount)
        return toWithdrawalRead(self.createWithdrawal.execute(account, data.amount, data.reason))
