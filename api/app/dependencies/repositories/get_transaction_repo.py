from typing import Annotated
from fastapi import Depends
from app.dependencies.get_session import SessionDep
from app.repository.transactionRepository import TransactionRepository


def get_transaction_repo(session: SessionDep) -> TransactionRepository:
    return TransactionRepository(session)


TransactionRepoDep = Annotated[TransactionRepository, Depends(get_transaction_repo)]
