from uuid import UUID
from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.exceptions.user.userNotFoundException import UserNotFoundException
from app.modules.user import User
from app.repository.userRepository import UserRepository
from app.schemas.userSchemas import UserStatusUpdate


class ChangeUserStatusAction:
    def __init__(self, uow: UnitOfWork, userRepo: UserRepository):
        self.uow = uow
        self.userRepo = userRepo

    @transactional
    def execute(self, user_id: UUID, data: UserStatusUpdate) -> User:
        user = self.userRepo.get(user_id)
        if user is None:
            raise UserNotFoundException(user_id)
        user.status = data.status
        return user
