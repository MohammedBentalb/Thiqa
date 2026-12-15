from enum import Enum


class RoleTypeEnum(str, Enum):
    CLIENT = "CLIENT"
    MANAGER = "MANAGER"
    ADMIN = "ADMIN"