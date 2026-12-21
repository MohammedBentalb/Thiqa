from uuid import UUID
from app.exceptions.commonExceptions import NotFoundException


class AssignmentNotFoundException(NotFoundException):
    code = 'ASSIGNMENT_NOT_FOUND'
    def __init__(self, client_id: UUID):
        super().__init__('This client has no manager', {'client_id': str(client_id)})
