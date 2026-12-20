from typing import Annotated
from fastapi import Depends
from app.actions.user.changeUserStatusAction import ChangeUserStatusAction
from app.actions.user.checkRoleAction import CheckRoleAction
from app.actions.user.checkStatusAction import CheckStatusAction
from app.actions.user.checkUserStatusAction import CheckUserStatusAction
from app.actions.user.createUserAction import CreateUserAction
from app.actions.user.getUserAction import GetUserAction
from app.actions.user.listUsersAction import ListUsersAction
from app.actions.user.updateUserAction import UpdateUserAction
from app.dependencies.get_transitions import UserStatusTransitionDep
from app.dependencies.get_uow import UowDep
from app.dependencies.repositories.get_role_repo import RoleRepoDep
from app.dependencies.repositories.get_user_repo import UserRepoDep


def get_create_user_action(uow: UowDep, userRepo: UserRepoDep, roleRepo: RoleRepoDep) -> CreateUserAction:
    return CreateUserAction(uow, userRepo, roleRepo)


def get_get_user_action(userRepo: UserRepoDep) -> GetUserAction:
    return GetUserAction(userRepo)


def get_list_users_action(userRepo: UserRepoDep) -> ListUsersAction:
    return ListUsersAction(userRepo)


def get_update_user_action(uow: UowDep, userRepo: UserRepoDep) -> UpdateUserAction:
    return UpdateUserAction(uow, userRepo)


def get_check_user_status_action(transition: UserStatusTransitionDep) -> CheckUserStatusAction:
    return CheckUserStatusAction(transition)


def get_change_user_status_action(uow: UowDep) -> ChangeUserStatusAction:
    return ChangeUserStatusAction(uow)


def get_check_role_action() -> CheckRoleAction:
    return CheckRoleAction()


def get_check_status_action() -> CheckStatusAction:
    return CheckStatusAction()


CreateUserActionDep = Annotated[CreateUserAction, Depends(get_create_user_action)]
GetUserActionDep = Annotated[GetUserAction, Depends(get_get_user_action)]
ListUsersActionDep = Annotated[ListUsersAction, Depends(get_list_users_action)]
UpdateUserActionDep = Annotated[UpdateUserAction, Depends(get_update_user_action)]
CheckUserStatusActionDep = Annotated[CheckUserStatusAction, Depends(get_check_user_status_action)]
ChangeUserStatusActionDep = Annotated[ChangeUserStatusAction, Depends(get_change_user_status_action)]
CheckRoleActionDep = Annotated[CheckRoleAction, Depends(get_check_role_action)]
CheckStatusActionDep = Annotated[CheckStatusAction, Depends(get_check_status_action)]
