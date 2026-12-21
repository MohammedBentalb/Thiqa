from uuid import UUID
from app.exceptions.commonExceptions import NotFoundException


class TransactionNotFoundException(NotFoundException):
    code = 'TRANSACTION_NOT_FOUND'
    def __init__(self, id: UUID):
        super().__init__(f'Transaction {id} not found', {'id': str(id)})
