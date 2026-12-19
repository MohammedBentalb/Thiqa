from uuid import UUID
from app.exceptions.commonExceptions import BusinessRuleException


class InvalidRoleException(BusinessRuleException):
    code = 'INVALID_ROLE'
    def __init__(self, id: UUID):
        super().__init__('User does not have the required role', {'id': str(id)})
