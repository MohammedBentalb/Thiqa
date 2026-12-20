from typing import Annotated
from fastapi import Depends
from app.dependencies.get_session import SessionDep
from app.repository.accountRepository import AccountRepository


def get_account_repo(session: SessionDep) -> AccountRepository:
    return AccountRepository(session)


AccountRepoDep = Annotated[AccountRepository, Depends(get_account_repo)]
