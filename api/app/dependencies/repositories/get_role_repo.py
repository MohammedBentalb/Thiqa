from typing import Annotated
from fastapi import Depends
from app.dependencies.get_session import SessionDep
from app.repository.roleRepository import RoleRepository


def get_role_repo(session: SessionDep) -> RoleRepository:
    return RoleRepository(session)


RoleRepoDep = Annotated[RoleRepository, Depends(get_role_repo)]
