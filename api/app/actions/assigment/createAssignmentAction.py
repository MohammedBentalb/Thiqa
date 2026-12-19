from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.modules.assignment import Assignment
from app.modules.user import User
from app.repository.assignmentRepository import AssignmentRepository


class CreateAssignmentAction:
    def __init__(self, uow: UnitOfWork, assignmentRepo: AssignmentRepository):
        self.uow = uow
        self.assignmentRepo = assignmentRepo

    @transactional
    def execute(self, client: User, manager: User) -> Assignment:
        assignment = Assignment(client_id=client.id, manager_id=manager.id)
        self.assignmentRepo.add(assignment)
        return assignment
