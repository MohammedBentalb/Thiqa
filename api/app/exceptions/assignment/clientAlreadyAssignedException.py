from uuid import UUID
from app.exceptions.commonExceptions import ConflictException


class ClientAlreadyAssignedException(ConflictException):
    code = 'CLIENT_ALREADY_ASSIGNED'
    def __init__(self, client_id: UUID):
        super().__init__('This client already has a manager', {'client_id': str(client_id)})
