from typing import Annotated
from fastapi import Depends
from app.core.uow import UnitOfWork
from app.dependencies.get_session import SessionDep


def get_uow(session: SessionDep) -> UnitOfWork:
    return UnitOfWork(session)


UowDep = Annotated[UnitOfWork, Depends(get_uow)]
