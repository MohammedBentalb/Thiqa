from uuid import UUID
from app.exceptions.commonExceptions import BusinessRuleException


class InvalidManagerRoleException(BusinessRuleException):
    code = 'INVALID_MANAGER_ROLE'
    def __init__(self, id: UUID):
        super().__init__('User is not a manager', {'id': str(id)})
