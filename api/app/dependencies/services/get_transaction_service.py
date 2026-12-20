from typing import Annotated
from fastapi import Depends
from app.dependencies.actions.get_account_actions import CheckAccountActiveActionDep, GetAccountForUpdateActionDep
from app.dependencies.actions.get_transaction_actions import CreateDepositActionDep
from app.dependencies.actions.get_user_actions import CheckStatusActionDep
from app.services.transactionService import TransactionService


def get_transaction_service(getAccount: GetAccountForUpdateActionDep, checkAccountActive: CheckAccountActiveActionDep,
                            checkStatus: CheckStatusActionDep, createDeposit: CreateDepositActionDep) -> TransactionService:
    return TransactionService(getAccount, checkAccountActive, checkStatus, createDeposit)


TransactionServiceDep = Annotated[TransactionService, Depends(get_transaction_service)]
