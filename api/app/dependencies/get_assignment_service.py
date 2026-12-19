from typing import Annotated
from fastapi import Depends
from app.dependencies.get_actions import CheckAssignmentActionDep, CreateAssignmentActionDep, GetUserActionDep
from app.services.assignmentService import AssignmentService


def get_assignment_service(getUser: GetUserActionDep, checkAssignment: CheckAssignmentActionDep,
                           createAssignment: CreateAssignmentActionDep) -> AssignmentService:
    return AssignmentService(getUser, checkAssignment, createAssignment)


AssignmentServiceDep = Annotated[AssignmentService, Depends(get_assignment_service)]
