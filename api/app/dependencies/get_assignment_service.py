from typing import Annotated
from fastapi import Depends
from app.dependencies.get_actions import (CheckAssignmentActionDep, CheckRoleActionDep, CheckStatusActionDep,
                                          CreateAssignmentActionDep, GetClientAssignmentActionDep, GetUserActionDep,
                                          ListAssignmentsActionDep, ReassignClientActionDep)
from app.services.assignmentService import AssignmentService


def get_assignment_service(getUser: GetUserActionDep, checkRole: CheckRoleActionDep, checkStatus: CheckStatusActionDep,
                           checkAssignment: CheckAssignmentActionDep, createAssignment: CreateAssignmentActionDep,
                           getClientAssignment: GetClientAssignmentActionDep, reassignClient: ReassignClientActionDep,
                           listAssignments: ListAssignmentsActionDep) -> AssignmentService:
    return AssignmentService(getUser, checkRole, checkStatus, checkAssignment, createAssignment, getClientAssignment, reassignClient, listAssignments)


AssignmentServiceDep = Annotated[AssignmentService, Depends(get_assignment_service)]
