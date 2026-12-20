from typing import Annotated
from fastapi import Depends
from app.actions.assignment.checkAssignmentAction import CheckAssignmentAction
from app.actions.assignment.createAssignmentAction import CreateAssignmentAction
from app.actions.assignment.getClientAssignmentAction import GetClientAssignmentAction
from app.actions.assignment.listAssignmentsAction import ListAssignmentsAction
from app.actions.assignment.reassignClientAction import ReassignClientAction
from app.dependencies.get_uow import UowDep
from app.dependencies.repositories.get_assignment_repo import AssignmentRepoDep


def get_create_assignment_action(uow: UowDep, assignmentRepo: AssignmentRepoDep) -> CreateAssignmentAction:
    return CreateAssignmentAction(uow, assignmentRepo)


def get_check_assignment_action(assignmentRepo: AssignmentRepoDep) -> CheckAssignmentAction:
    return CheckAssignmentAction(assignmentRepo)


def get_get_client_assignment_action(assignmentRepo: AssignmentRepoDep) -> GetClientAssignmentAction:
    return GetClientAssignmentAction(assignmentRepo)


def get_reassign_client_action(uow: UowDep, assignmentRepo: AssignmentRepoDep) -> ReassignClientAction:
    return ReassignClientAction(uow, assignmentRepo)


def get_list_assignments_action(assignmentRepo: AssignmentRepoDep) -> ListAssignmentsAction:
    return ListAssignmentsAction(assignmentRepo)


CreateAssignmentActionDep = Annotated[CreateAssignmentAction, Depends(get_create_assignment_action)]
CheckAssignmentActionDep = Annotated[CheckAssignmentAction, Depends(get_check_assignment_action)]
GetClientAssignmentActionDep = Annotated[GetClientAssignmentAction, Depends(get_get_client_assignment_action)]
ReassignClientActionDep = Annotated[ReassignClientAction, Depends(get_reassign_client_action)]
ListAssignmentsActionDep = Annotated[ListAssignmentsAction, Depends(get_list_assignments_action)]
