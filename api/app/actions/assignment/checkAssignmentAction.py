from app.exceptions.assignment.clientAlreadyAssignedException import ClientAlreadyAssignedException
from app.modules.user import User
from app.repository.assignmentRepository import AssignmentRepository


class CheckAssignmentAction:
    def __init__(self, assignmentRepo: AssignmentRepository):
        self.assignmentRepo = assignmentRepo

    def execute(self, client: User) -> None:
        if self.assignmentRepo.get_by_client(client.id) is not None:
            raise ClientAlreadyAssignedException(client.id)
