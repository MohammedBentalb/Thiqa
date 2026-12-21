from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.modules.user import User
from app.schemas.userSchemas import UserStatusUpdate


class ChangeUserStatusAction:
    def __init__(self, uow: UnitOfWork):
        self.uow = uow

    @transactional
    def execute(self, user: User, data: UserStatusUpdate) -> User:
        user.status = data.status
        return user
