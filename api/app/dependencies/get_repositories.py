from typing import Annotated
from fastapi import Depends
from app.repository.accountRepository import AccountRepository
from app.repository.assignmentRepository import AssignmentRepository
from app.dependencies.get_session import SessionDep
from app.repository.roleRepository import RoleRepository
from app.repository.userRepository import UserRepository


def get_user_repo(session: SessionDep) -> UserRepository:
    return UserRepository(session)


def get_role_repo(session: SessionDep) -> RoleRepository:
    return RoleRepository(session)


def get_assignment_repo(session: SessionDep) -> AssignmentRepository:
    return AssignmentRepository(session)


def get_account_repo(session: SessionDep) -> AccountRepository:
    return AccountRepository(session)


UserRepoDep = Annotated[UserRepository, Depends(get_user_repo)]
RoleRepoDep = Annotated[RoleRepository, Depends(get_role_repo)]
AssignmentRepoDep = Annotated[AssignmentRepository, Depends(get_assignment_repo)]
AccountRepoDep = Annotated[AccountRepository, Depends(get_account_repo)]
