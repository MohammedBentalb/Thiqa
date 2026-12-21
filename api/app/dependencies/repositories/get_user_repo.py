from typing import Annotated
from fastapi import Depends
from app.dependencies.get_session import SessionDep
from app.repository.userRepository import UserRepository


def get_user_repo(session: SessionDep) -> UserRepository:
    return UserRepository(session)


UserRepoDep = Annotated[UserRepository, Depends(get_user_repo)]
