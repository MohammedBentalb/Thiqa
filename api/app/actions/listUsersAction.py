from app.mappers.userMapper import toUserPage
from app.repository.userRepository import UserRepository
from app.schemas.pageSchemas import Page
from app.schemas.userSchemas import UserFilters, UserRead


class ListUsersAction:
    def __init__(self, userRepo: UserRepository):
        self.userRepo = userRepo

    def execute(self, filters: UserFilters) -> Page[UserRead]:
        users, total = self.userRepo.search(filters.q, filters.role, filters.status, filters.sort, filters.size, (filters.page - 1) * filters.size)
        return toUserPage(users, total, filters.page, filters.size)
