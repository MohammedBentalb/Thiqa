from typing import Annotated
from fastapi import Depends
from app.core.status import UserStatusTransition


def get_user_status_transition() -> UserStatusTransition:
    return UserStatusTransition()


UserStatusTransitionDep = Annotated[UserStatusTransition, Depends(get_user_status_transition)]
