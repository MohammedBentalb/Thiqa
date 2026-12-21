from app.helpers.status import UserStatusTransition
from app.enums.userStatusEnum import UserStatusEnum
from app.modules.user import User


class CheckUserStatusAction:
    def __init__(self, transition: UserStatusTransition):
        self.transition = transition

    def execute(self, user: User, status: UserStatusEnum) -> None:
        self.transition.ensure(user.status, status)
