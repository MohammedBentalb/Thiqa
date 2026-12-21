from datetime import datetime, timezone
from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.modules.assignment import Assignment
from app.modules.user import User
from app.repository.assignmentRepository import AssignmentRepository


class ReassignClientAction:
    def __init__(self, uow: UnitOfWork, assignmentRepo: AssignmentRepository):
        self.uow = uow
        self.assignmentRepo = assignmentRepo

    @transactional
    def execute(self, assignment: Assignment, manager: User) -> Assignment:
        if assignment.manager_id == manager.id:
            return assignment
        assignment.manager = manager
        assignment.assigned_at = datetime.now(timezone.utc)
        return assignment
