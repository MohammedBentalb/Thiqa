from uuid import UUID
from app.exceptions.commonExceptions import ForbiddenException


class ClientNotAssignedException(ForbiddenException):
    code = 'CLIENT_NOT_ASSIGNED'
    def __init__(self, client_id: UUID):
        super().__init__('This client is not assigned to you', {'client_id': str(client_id)})
