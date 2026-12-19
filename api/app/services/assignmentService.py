from app.actions.assigment.checkAssignmentAction import CheckAssignmentAction
from app.actions.assigment.createAssignmentAction import CreateAssignmentAction
from app.actions.getUserAction import GetUserAction
from app.mappers.assignmentMapper import toAssignmentRead
from app.schemas.assignmentSchemas import AssignmentCreate, AssignmentRead


class AssignmentService:
    def __init__(self, getUser: GetUserAction, checkAssignment: CheckAssignmentAction, createAssignment: CreateAssignmentAction):
        self.getUser = getUser
        self.checkAssignment = checkAssignment
        self.createAssignment = createAssignment

    def create_assignment(self, data: AssignmentCreate) -> AssignmentRead:
        client = self.getUser.execute(data.client_id)
        manager = self.getUser.execute(data.manager_id)
        self.checkAssignment.execute(client, manager)
        return toAssignmentRead(self.createAssignment.execute(client, manager))
