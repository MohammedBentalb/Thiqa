from uuid import UUID
from app.exceptions.commonExceptions import NotFoundException


class AccountNotFoundException(NotFoundException):
    code = 'ACCOUNT_NOT_FOUND'
    def __init__(self, id: UUID | str):
        super().__init__(f'Account {id} not found', {'id': str(id)})
