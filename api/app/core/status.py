from enum import Enum
from app.enums.accountStatusEnum import AccountStatusEnum
from app.enums.userStatusEnum import UserStatusEnum
from app.exceptions.commonExceptions import InvalidStatusTransitionException


class StatusTransition:
    transitions: dict[Enum, set[Enum]] = {}

    def ensure(self, current: Enum, target: Enum):
        if target not in self.transitions.get(current, set()):
            raise InvalidStatusTransitionException(current.value, target.value)


class UserStatusTransition(StatusTransition):
    transitions = {
        UserStatusEnum.ACTIVE: {UserStatusEnum.BLOCKED},
        UserStatusEnum.BLOCKED: {UserStatusEnum.ACTIVE},
    }


class AccountStatusTransition(StatusTransition):
    transitions = {
        AccountStatusEnum.ACTIVE: {AccountStatusEnum.BLOCKED},
        AccountStatusEnum.BLOCKED: {AccountStatusEnum.ACTIVE},
    }
