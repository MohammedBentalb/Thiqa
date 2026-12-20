from uuid import UUID
from app.actions.user.changeUserStatusAction import ChangeUserStatusAction
from app.actions.user.checkUserStatusAction import CheckUserStatusAction
from app.actions.user.createUserAction import CreateUserAction
from app.actions.user.getUserAction import GetUserAction
from app.actions.user.listUsersAction import ListUsersAction
from app.actions.user.updateUserAction import UpdateUserAction
from app.mappers.userMapper import toUserPage, toUserRead
from app.schemas.pageSchemas import Page
from app.schemas.userSchemas import UserCreate, UserFilters, UserRead, UserStatusUpdate, UserUpdate


class UserService:
    def __init__(self, createUser: CreateUserAction, getUser: GetUserAction, listUsers: ListUsersAction,
                 updateUser: UpdateUserAction, checkStatus: CheckUserStatusAction, changeStatus: ChangeUserStatusAction):
        self.createUser = createUser
        self.getUser = getUser
        self.listUsers = listUsers
        self.updateUser = updateUser
        self.checkStatus = checkStatus
        self.changeStatus = changeStatus

    def create(self, data: UserCreate) -> UserRead:
        return toUserRead(self.createUser.execute(data))

    def get(self, user_id: UUID) -> UserRead:
        return toUserRead(self.getUser.execute(user_id))

    def list(self, filters: UserFilters) -> Page[UserRead]:
        users, total = self.listUsers.execute(filters)
        return toUserPage(users, total, filters.page, filters.size)

    def update(self, user_id: UUID, data: UserUpdate) -> UserRead:
        return toUserRead(self.updateUser.execute(user_id, data))

    def change_status(self, user_id: UUID, data: UserStatusUpdate) -> UserRead:
        user = self.getUser.execute(user_id)
        self.checkStatus.execute(user, data.status)
        return toUserRead(self.changeStatus.execute(user, data))
