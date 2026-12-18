from uuid import UUID
from app.core.status import UserStatusTransition
from app.exceptions.user.userNotFoundException import UserNotFoundException
from app.repository.userRepository import UserRepository
from app.schemas.userSchemas import UserStatusUpdate


class CheckUserStatusAction:
    def __init__(self, userRepo: UserRepository, transition: UserStatusTransition):
        self.userRepo = userRepo
        self.transition = transition

    def execute(self, user_id: UUID, data: UserStatusUpdate) -> None:
        user = self.userRepo.get(user_id)
        if user is None:
            raise UserNotFoundException(user_id)
        self.transition.ensure(user.status, data.status)
