from app.exceptions.assignment.assignmentNotFoundException import AssignmentNotFoundException
from app.modules.assignment import Assignment
from app.modules.user import User
from app.repository.assignmentRepository import AssignmentRepository


class GetClientAssignmentAction:
    def __init__(self, assignmentRepo: AssignmentRepository):
        self.assignmentRepo = assignmentRepo

    def execute(self, client: User) -> Assignment:
        assignment = self.assignmentRepo.get_by_client(client.id)
        if assignment is None:
            raise AssignmentNotFoundException(client.id)
        return assignment
