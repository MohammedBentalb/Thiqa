from uuid import UUID
from app.actions.changeUserStatusAction import ChangeUserStatusAction
from app.actions.checkUserStatusAction import CheckUserStatusAction
from app.actions.createUserAction import CreateUserAction
from app.actions.getUserAction import GetUserAction
from app.actions.listUsersAction import ListUsersAction
from app.actions.updateUserAction import UpdateUserAction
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
        return self.createUser.execute(data)

    def get(self, user_id: UUID) -> UserRead:
        return self.getUser.execute(user_id)

    def list(self, filters: UserFilters) -> Page[UserRead]:
        return self.listUsers.execute(filters)

    def update(self, user_id: UUID, data: UserUpdate) -> UserRead:
        return self.updateUser.execute(user_id, data)

    def change_status(self, user_id: UUID, data: UserStatusUpdate) -> UserRead:
        self.checkStatus.execute(user_id, data)
        return self.changeStatus.execute(user_id, data)
