from app.modules.assignment import Assignment
from app.repository.assignmentRepository import AssignmentRepository
from app.schemas.assignmentSchemas import AssignmentFilters


class ListAssignmentsAction:
    def __init__(self, assignmentRepo: AssignmentRepository):
        self.assignmentRepo = assignmentRepo

    def execute(self, filters: AssignmentFilters) -> tuple[list[Assignment], int]:
        return self.assignmentRepo.search(filters.manager_id, filters.client_id, filters.sort, filters.size, (filters.page - 1) * filters.size)
