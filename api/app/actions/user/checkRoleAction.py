from app.enums.roleTypeEnum import RoleTypeEnum
from app.exceptions.assignment.invalidClientRoleException import InvalidClientRoleException
from app.exceptions.assignment.invalidManagerRoleException import InvalidManagerRoleException
from app.exceptions.user.invalidRoleException import InvalidRoleException
from app.modules.user import User

ROLE_EXCEPTIONS = {
    RoleTypeEnum.CLIENT: InvalidClientRoleException,
    RoleTypeEnum.MANAGER: InvalidManagerRoleException,
}


class CheckRoleAction:
    def execute(self, user: User, role: RoleTypeEnum) -> None:
        if user.role.name != role:
            raise ROLE_EXCEPTIONS.get(role, InvalidRoleException)(user.id)
