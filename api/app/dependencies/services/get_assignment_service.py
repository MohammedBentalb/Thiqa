from typing import Annotated
from fastapi import Depends
from app.dependencies.actions.get_assignment_actions import (CheckAssignmentActionDep, CreateAssignmentActionDep,
                                                             GetClientAssignmentActionDep, ListAssignmentsActionDep,
                                                             ReassignClientActionDep)
from app.dependencies.actions.get_user_actions import CheckRoleActionDep, CheckStatusActionDep, GetUserActionDep
from app.services.assignmentService import AssignmentService


def get_assignment_service(getUser: GetUserActionDep, checkRole: CheckRoleActionDep, checkStatus: CheckStatusActionDep,
                           checkAssignment: CheckAssignmentActionDep, createAssignment: CreateAssignmentActionDep,
                           getClientAssignment: GetClientAssignmentActionDep, reassignClient: ReassignClientActionDep,
                           listAssignments: ListAssignmentsActionDep) -> AssignmentService:
    return AssignmentService(getUser, checkRole, checkStatus, checkAssignment, createAssignment, getClientAssignment, reassignClient, listAssignments)


AssignmentServiceDep = Annotated[AssignmentService, Depends(get_assignment_service)]
