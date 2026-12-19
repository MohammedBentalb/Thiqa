from uuid import UUID
from app.exceptions.commonExceptions import BusinessRuleException


class ManagerBlockedException(BusinessRuleException):
    code = 'MANAGER_BLOCKED'
    def __init__(self, id: UUID):
        super().__init__('This manager is blocked', {'id': str(id)})
