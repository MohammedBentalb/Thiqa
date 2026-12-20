from app.modules.user import User
from app.repository.userRepository import UserRepository
from app.schemas.userSchemas import UserFilters


class ListUsersAction:
    def __init__(self, userRepo: UserRepository):
        self.userRepo = userRepo

    def execute(self, filters: UserFilters) -> tuple[list[User], int]:
        return self.userRepo.search(filters.q, filters.role, filters.status, filters.sort, filters.size, (filters.page - 1) * filters.size)
