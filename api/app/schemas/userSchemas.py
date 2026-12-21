from typing import Literal
from uuid import UUID
from pydantic import BaseModel, EmailStr, Field
from app.enums.roleTypeEnum import RoleTypeEnum
from app.enums.userStatusEnum import UserStatusEnum


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    family_name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    role: Literal[RoleTypeEnum.CLIENT, RoleTypeEnum.MANAGER]


class UserUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    family_name: str | None = Field(default=None, min_length=1, max_length=100)


class UserStatusUpdate(BaseModel):
    status: UserStatusEnum


class UserRead(BaseModel):
    id: UUID
    name: str
    family_name: str
    email: str
    status: UserStatusEnum
    role: RoleTypeEnum


class UserFilters(BaseModel):
    page: int = Field(default=1, ge=1)
    size: int = Field(default=20, ge=1, le=100)
    q: str | None = None
    role: RoleTypeEnum | None = None
    status: UserStatusEnum | None = None
    sort: str = 'id'
