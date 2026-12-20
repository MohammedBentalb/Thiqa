from app.enums.userStatusEnum import UserStatusEnum
from app.exceptions.user.invalidUserStatusException import InvalidUserStatusException
from app.modules.user import User


class CheckStatusAction:
    def execute(self, user: User, status: UserStatusEnum) -> None:
        if user.status != status:
            raise InvalidUserStatusException(user.id, status.value, user.status.value)
