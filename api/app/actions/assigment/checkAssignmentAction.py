from app.enums.roleTypeEnum import RoleTypeEnum
from app.enums.userStatusEnum import UserStatusEnum
from app.exceptions.assignment.clientAlreadyAssignedException import ClientAlreadyAssignedException
from app.exceptions.assignment.invalidClientRoleException import InvalidClientRoleException
from app.exceptions.assignment.invalidManagerRoleException import InvalidManagerRoleException
from app.exceptions.assignment.managerBlockedException import ManagerBlockedException
from app.modules.user import User
from app.repository.assignmentRepository import AssignmentRepository


class CheckAssignmentAction:
    def __init__(self, assignmentRepo: AssignmentRepository):
        self.assignmentRepo = assignmentRepo

    def execute(self, client: User, manager: User) -> None:
        if client.role.name != RoleTypeEnum.CLIENT:
            raise InvalidClientRoleException(client.id)
        if manager.role.name != RoleTypeEnum.MANAGER:
            raise InvalidManagerRoleException(manager.id)
        if manager.status == UserStatusEnum.BLOCKED:
            raise ManagerBlockedException(manager.id)
        if self.assignmentRepo.get_by_client(client.id) is not None:
            raise ClientAlreadyAssignedException(client.id)
