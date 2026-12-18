from uuid import UUID
from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.exceptions.user.userNotFoundException import UserNotFoundException
from app.mappers.userMapper import applyUserUpdate, toUserRead
from app.repository.userRepository import UserRepository
from app.schemas.userSchemas import UserRead, UserUpdate


class UpdateUserAction:
    def __init__(self, uow: UnitOfWork, userRepo: UserRepository):
        self.uow = uow
        self.userRepo = userRepo

    @transactional
    def execute(self, user_id: UUID, data: UserUpdate) -> UserRead:
        user = self.userRepo.get(user_id)
        if user is None:
            raise UserNotFoundException(user_id)
        return toUserRead(applyUserUpdate(user, data))
