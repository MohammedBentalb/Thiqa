from uuid import UUID
from app.exceptions.commonExceptions import BusinessRuleException


class InvalidClientRoleException(BusinessRuleException):
    code = 'INVALID_CLIENT_ROLE'
    def __init__(self, id: UUID):
        super().__init__('User is not a client', {'id': str(id)})
