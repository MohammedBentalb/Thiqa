from typing import Annotated
from fastapi import Depends
from app.actions.transaction.createDepositAction import CreateDepositAction
from app.dependencies.get_uow import UowDep
from app.dependencies.repositories.get_transaction_repo import TransactionRepoDep


def get_create_deposit_action(uow: UowDep, transactionRepo: TransactionRepoDep) -> CreateDepositAction:
    return CreateDepositAction(uow, transactionRepo)


CreateDepositActionDep = Annotated[CreateDepositAction, Depends(get_create_deposit_action)]
