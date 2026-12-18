from uuid import UUID
from app.exceptions.user.userNotFoundException import UserNotFoundException
from app.mappers.userMapper import toUserRead
from app.repository.userRepository import UserRepository
from app.schemas.userSchemas import UserRead


class GetUserAction:
    def __init__(self, userRepo: UserRepository):
        self.userRepo = userRepo

    def execute(self, user_id: UUID) -> UserRead:
        user = self.userRepo.get(user_id)
        if user is None:
            raise UserNotFoundException(user_id)
        return toUserRead(user)
