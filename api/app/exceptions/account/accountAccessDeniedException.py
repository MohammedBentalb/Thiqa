from uuid import UUID
from app.exceptions.commonExceptions import ForbiddenException


class AccountAccessDeniedException(ForbiddenException):
    code = 'ACCOUNT_ACCESS_DENIED'
    def __init__(self, id: UUID):
        super().__init__('This account does not belong to you', {'id': str(id)})
