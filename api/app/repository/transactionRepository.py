from app.modules.transaction import Transaction
from app.repository.baseRepository import BaseRepository


class TransactionRepository(BaseRepository[Transaction]):
    model = Transaction
