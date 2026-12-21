from uuid import UUID
from app.actions.assignment.checkAssignmentAction import CheckAssignmentAction
from app.actions.assignment.createAssignmentAction import CreateAssignmentAction
from app.actions.assignment.getClientAssignmentAction import GetClientAssignmentAction
from app.actions.assignment.listAssignmentsAction import ListAssignmentsAction
from app.actions.assignment.reassignClientAction import ReassignClientAction
from app.actions.user.checkRoleAction import CheckRoleAction
from app.actions.user.checkStatusAction import CheckStatusAction
from app.actions.user.getUserAction import GetUserAction
from app.enums.roleTypeEnum import RoleTypeEnum
from app.enums.userStatusEnum import UserStatusEnum
from app.mappers.assignmentMapper import toAssignmentPage, toAssignmentRead
from app.schemas.assignmentSchemas import AssignmentCreate, AssignmentFilters, AssignmentRead, AssignmentUpdate
from app.schemas.pageSchemas import Page


class AssignmentService:
    def __init__(self, getUser: GetUserAction, checkRole: CheckRoleAction, checkStatus: CheckStatusAction,
                 checkAssignment: CheckAssignmentAction, createAssignment: CreateAssignmentAction,
                 getClientAssignment: GetClientAssignmentAction, reassignClient: ReassignClientAction,
                 listAssignments: ListAssignmentsAction):
        self.getUser = getUser
        self.checkRole = checkRole
        self.checkStatus = checkStatus
        self.checkAssignment = checkAssignment
        self.createAssignment = createAssignment
        self.getClientAssignment = getClientAssignment
        self.reassignClient = reassignClient
        self.listAssignments = listAssignments

    def create_assignment(self, data: AssignmentCreate) -> AssignmentRead:
        client = self.getUser.execute(data.client_id)
        manager = self.getUser.execute(data.manager_id)
        self.checkRole.execute(client, RoleTypeEnum.CLIENT)
        self.checkRole.execute(manager, RoleTypeEnum.MANAGER)
        self.checkStatus.execute(manager, UserStatusEnum.ACTIVE)
        self.checkAssignment.execute(client)
        return toAssignmentRead(self.createAssignment.execute(client, manager))

    def reassign_client(self, client_id: UUID, data: AssignmentUpdate) -> AssignmentRead:
        client = self.getUser.execute(client_id)
        manager = self.getUser.execute(data.manager_id)
        self.checkRole.execute(client, RoleTypeEnum.CLIENT)
        self.checkRole.execute(manager, RoleTypeEnum.MANAGER)
        self.checkStatus.execute(manager, UserStatusEnum.ACTIVE)
        assignment = self.getClientAssignment.execute(client)
        return toAssignmentRead(self.reassignClient.execute(assignment, manager))

    def list_assignments(self, filters: AssignmentFilters) -> Page[AssignmentRead]:
        assignments, total = self.listAssignments.execute(filters)
        return toAssignmentPage(assignments, total, filters.page, filters.size)
