from typing import Annotated
from fastapi import Depends
from app.dependencies.actions.get_user_actions import (ChangeUserStatusActionDep, CheckUserStatusActionDep,
                                                       CreateUserActionDep, GetUserActionDep, ListUsersActionDep,
                                                       UpdateUserActionDep)
from app.services.userService import UserService


def get_user_service(createUser: CreateUserActionDep, getUser: GetUserActionDep, listUsers: ListUsersActionDep,
                     updateUser: UpdateUserActionDep, checkStatus: CheckUserStatusActionDep,
                     changeStatus: ChangeUserStatusActionDep) -> UserService:
    return UserService(createUser, getUser, listUsers, updateUser, checkStatus, changeStatus)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]