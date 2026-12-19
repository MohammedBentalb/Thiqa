from uuid import UUID
from app.exceptions.commonExceptions import BusinessRuleException


class InvalidUserStatusException(BusinessRuleException):
    code = 'INVALID_USER_STATUS'
    def __init__(self, id: UUID, expected: str, actual: str):
        super().__init__(f'User status must be {expected} but is {actual}', {'id': str(id), 'expected': expected, 'actual': actual})
