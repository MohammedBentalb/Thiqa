from uuid import UUID
from app.exceptions.user.userNotFoundException import UserNotFoundException
from app.modules.user import User
from app.repository.userRepository import UserRepository


class GetUserAction:
    def __init__(self, userRepo: UserRepository):
        self.userRepo = userRepo

    def execute(self, user_id: UUID) -> User:
        user = self.userRepo.get(user_id)
        if user is None:
            raise UserNotFoundException(user_id)
        return user
