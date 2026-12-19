from app.modules.assignment import Assignment
from app.schemas.assignmentSchemas import AssignmentRead


def toAssignmentRead(assignment: Assignment) -> AssignmentRead:
    return AssignmentRead(id=assignment.id, client_id=assignment.client_id, manager_id=assignment.manager_id, assigned_at=assignment.assigned_at)
