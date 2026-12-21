from typing import Annotated
from fastapi import Depends
from app.actions.transaction.checkWithdrawalLimitsAction import CheckWithdrawalLimitsAction
from app.actions.transaction.createDepositAction import CreateDepositAction
from app.actions.transaction.createWithdrawalAction import CreateWithdrawalAction
from app.dependencies.get_limits import WithdrawalLimitsDep
from app.dependencies.get_uow import UowDep
from app.dependencies.repositories.get_transaction_repo import TransactionRepoDep


def get_create_deposit_action(uow: UowDep, transactionRepo: TransactionRepoDep) -> CreateDepositAction:
    return CreateDepositAction(uow, transactionRepo)


def get_create_withdrawal_action(uow: UowDep, transactionRepo: TransactionRepoDep) -> CreateWithdrawalAction:
    return CreateWithdrawalAction(uow, transactionRepo)


def get_check_withdrawal_limits_action(transactionRepo: TransactionRepoDep, limits: WithdrawalLimitsDep) -> CheckWithdrawalLimitsAction:
    return CheckWithdrawalLimitsAction(transactionRepo, limits)


CreateDepositActionDep = Annotated[CreateDepositAction, Depends(get_create_deposit_action)]
CreateWithdrawalActionDep = Annotated[CreateWithdrawalAction, Depends(get_create_withdrawal_action)]
CheckWithdrawalLimitsActionDep = Annotated[CheckWithdrawalLimitsAction, Depends(get_check_withdrawal_limits_action)]
