from uuid import UUID
from app.exceptions.commonExceptions import NotFoundException


class UserNotFoundException(NotFoundException):
    code = 'USER_NOT_FOUND'
    def __init__(self, id: UUID):
        super().__init__(f'User {id} not found', {'id': str(id)})
