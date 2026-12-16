from uuid import UUID
from app.exceptions.commonExceptions import BusinessRuleException


class AccountBlockedException(BusinessRuleException):
    code = 'ACCOUNT_BLOCKED'
    def __init__(self, id: UUID):
        super().__init__('Account is blocked', {'id': str(id)})
