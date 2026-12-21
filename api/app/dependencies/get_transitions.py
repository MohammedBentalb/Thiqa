from typing import Annotated
from fastapi import Depends
from app.helpers.status import AccountStatusTransition, UserStatusTransition


def get_user_status_transition() -> UserStatusTransition:
    return UserStatusTransition()


def get_account_status_transition() -> AccountStatusTransition:
    return AccountStatusTransition()


UserStatusTransitionDep = Annotated[UserStatusTransition, Depends(get_user_status_transition)]
AccountStatusTransitionDep = Annotated[AccountStatusTransition, Depends(get_account_status_transition)]
