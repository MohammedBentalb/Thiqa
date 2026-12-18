from typing import Annotated
from fastapi import Depends
from app.dependencies.get_session import SessionDep
from app.repository.roleRepository import RoleRepository
from app.repository.userRepository import UserRepository


def get_user_repo(session: SessionDep) -> UserRepository:
    return UserRepository(session)


def get_role_repo(session: SessionDep) -> RoleRepository:
    return RoleRepository(session)


UserRepoDep = Annotated[UserRepository, Depends(get_user_repo)]
RoleRepoDep = Annotated[RoleRepository, Depends(get_role_repo)]
