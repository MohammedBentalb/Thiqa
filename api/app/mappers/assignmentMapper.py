from math import ceil
from app.mappers.userMapper import toUserRead
from app.modules.assignment import Assignment
from app.schemas.assignmentSchemas import AssignmentRead
from app.schemas.pageSchemas import Page


def toAssignmentRead(assignment: Assignment) -> AssignmentRead:
    return AssignmentRead(id=assignment.id, client=toUserRead(assignment.client), manager=toUserRead(assignment.manager), assigned_at=assignment.assigned_at)


def toAssignmentPage(assignments: list[Assignment], total: int, page: int, size: int) -> Page[AssignmentRead]:
    return Page[AssignmentRead](items=[toAssignmentRead(assignment) for assignment in assignments], total=total,
                                page=page, size=size, pages=ceil(total / size))
