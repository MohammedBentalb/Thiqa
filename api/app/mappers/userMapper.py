from math import ceil
from app.modules.user import User
from app.schemas.pageSchemas import Page
from app.schemas.userSchemas import UserRead, UserUpdate


def toUserRead(user: User) -> UserRead:
    return UserRead(id=user.id, name=user.name, family_name=user.family_name, email=user.email, status=user.status, role=user.role.name)


def toUserPage(users: list[User], total: int, page: int, size: int) -> Page[UserRead]:
    return Page[UserRead](items=[toUserRead(user) for user in users], total=total, page=page, size=size, pages=ceil(total / size))


def applyUserUpdate(user: User, data: UserUpdate) -> User:
    for field, value in data.model_dump(exclude_none=True).items():
        setattr(user, field, value)
    return user
