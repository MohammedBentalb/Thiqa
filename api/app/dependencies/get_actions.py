from typing import Annotated
from fastapi import Depends
from app.actions.changeUserStatusAction import ChangeUserStatusAction
from app.actions.checkUserStatusAction import CheckUserStatusAction
from app.actions.createUserAction import CreateUserAction
from app.actions.getUserAction import GetUserAction
from app.actions.listUsersAction import ListUsersAction
from app.actions.updateUserAction import UpdateUserAction
from app.dependencies.get_repositories import RoleRepoDep, UserRepoDep
from app.dependencies.get_transitions import UserStatusTransitionDep
from app.dependencies.get_uow import UowDep


def get_create_user_action(uow: UowDep, userRepo: UserRepoDep, roleRepo: RoleRepoDep) -> CreateUserAction:
    return CreateUserAction(uow, userRepo, roleRepo)


def get_get_user_action(userRepo: UserRepoDep) -> GetUserAction:
    return GetUserAction(userRepo)


def get_list_users_action(userRepo: UserRepoDep) -> ListUsersAction:
    return ListUsersAction(userRepo)


def get_update_user_action(uow: UowDep, userRepo: UserRepoDep) -> UpdateUserAction:
    return UpdateUserAction(uow, userRepo)


def get_check_user_status_action(userRepo: UserRepoDep, transition: UserStatusTransitionDep) -> CheckUserStatusAction:
    return CheckUserStatusAction(userRepo, transition)


def get_change_user_status_action(uow: UowDep, userRepo: UserRepoDep) -> ChangeUserStatusAction:
    return ChangeUserStatusAction(uow, userRepo)


CreateUserActionDep = Annotated[CreateUserAction, Depends(get_create_user_action)]
GetUserActionDep = Annotated[GetUserAction, Depends(get_get_user_action)]
ListUsersActionDep = Annotated[ListUsersAction, Depends(get_list_users_action)]
UpdateUserActionDep = Annotated[UpdateUserAction, Depends(get_update_user_action)]
CheckUserStatusActionDep = Annotated[CheckUserStatusAction, Depends(get_check_user_status_action)]
ChangeUserStatusActionDep = Annotated[ChangeUserStatusAction, Depends(get_change_user_status_action)]
