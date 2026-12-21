from typing import Annotated
from fastapi import Depends
from app.dependencies.actions.get_account_actions import (CheckAccountActiveActionDep, CheckFundsActionDep,
                                                          GetAccountForUpdateActionDep)
from app.dependencies.actions.get_transaction_actions import (CheckWithdrawalLimitsActionDep, CreateDepositActionDep,
                                                              CreateWithdrawalActionDep)
from app.dependencies.actions.get_user_actions import CheckStatusActionDep
from app.services.transactionService import TransactionService


def get_transaction_service(getAccount: GetAccountForUpdateActionDep, checkAccountActive: CheckAccountActiveActionDep,
                            checkStatus: CheckStatusActionDep, checkFunds: CheckFundsActionDep,
                            checkWithdrawalLimits: CheckWithdrawalLimitsActionDep, createDeposit: CreateDepositActionDep,
                            createWithdrawal: CreateWithdrawalActionDep) -> TransactionService:
    return TransactionService(getAccount, checkAccountActive, checkStatus, checkFunds, checkWithdrawalLimits,
                              createDeposit, createWithdrawal)


TransactionServiceDep = Annotated[TransactionService, Depends(get_transaction_service)]
