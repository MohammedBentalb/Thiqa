from typing import Annotated
from fastapi import Depends
from app.actions.account.changeAccountStatusAction import ChangeAccountStatusAction
from app.actions.account.checkAccountAction import CheckAccountAction
from app.actions.account.checkAccountStatusAction import CheckAccountStatusAction
from app.actions.account.createAccountAction import CreateAccountAction
from app.actions.account.getAccountAction import GetAccountAction
from app.actions.account.listAccountsAction import ListAccountsAction
from app.actions.assignment.checkAssignmentAction import CheckAssignmentAction
from app.actions.assignment.createAssignmentAction import CreateAssignmentAction
from app.actions.assignment.getClientAssignmentAction import GetClientAssignmentAction
from app.actions.assignment.listAssignmentsAction import ListAssignmentsAction
from app.actions.assignment.reassignClientAction import ReassignClientAction
from app.actions.user.changeUserStatusAction import ChangeUserStatusAction
from app.actions.user.checkRoleAction import CheckRoleAction
from app.actions.user.checkStatusAction import CheckStatusAction
from app.actions.user.checkUserStatusAction import CheckUserStatusAction
from app.actions.user.createUserAction import CreateUserAction
from app.actions.user.getUserAction import GetUserAction
from app.actions.user.listUsersAction import ListUsersAction
from app.actions.user.updateUserAction import UpdateUserAction
from app.dependencies.get_generators import AccountNumberGeneratorDep
from app.dependencies.get_repositories import AccountRepoDep, AssignmentRepoDep, RoleRepoDep, UserRepoDep
from app.dependencies.get_transitions import AccountStatusTransitionDep, UserStatusTransitionDep
from app.dependencies.get_uow import UowDep


def get_create_user_action(uow: UowDep, userRepo: UserRepoDep, roleRepo: RoleRepoDep) -> CreateUserAction:
    return CreateUserAction(uow, userRepo, roleRepo)


def get_get_user_action(userRepo: UserRepoDep) -> GetUserAction:
    return GetUserAction(userRepo)


def get_list_users_action(userRepo: UserRepoDep) -> ListUsersAction:
    return ListUsersAction(userRepo)


def get_update_user_action(uow: UowDep, userRepo: UserRepoDep) -> UpdateUserAction:
    return UpdateUserAction(uow, userRepo)


def get_check_user_status_action(transition: UserStatusTransitionDep) -> CheckUserStatusAction:
    return CheckUserStatusAction(transition)


def get_change_user_status_action(uow: UowDep) -> ChangeUserStatusAction:
    return ChangeUserStatusAction(uow)


def get_check_role_action() -> CheckRoleAction:
    return CheckRoleAction()


def get_check_status_action() -> CheckStatusAction:
    return CheckStatusAction()

CreateUserActionDep = Annotated[CreateUserAction, Depends(get_create_user_action)]
GetUserActionDep = Annotated[GetUserAction, Depends(get_get_user_action)]
ListUsersActionDep = Annotated[ListUsersAction, Depends(get_list_users_action)]
UpdateUserActionDep = Annotated[UpdateUserAction, Depends(get_update_user_action)]
CheckUserStatusActionDep = Annotated[CheckUserStatusAction, Depends(get_check_user_status_action)]
ChangeUserStatusActionDep = Annotated[ChangeUserStatusAction, Depends(get_change_user_status_action)]
CheckRoleActionDep = Annotated[CheckRoleAction, Depends(get_check_role_action)]
CheckStatusActionDep = Annotated[CheckStatusAction, Depends(get_check_status_action)]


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


def get_check_account_action(accountRepo: AccountRepoDep) -> CheckAccountAction:
    return CheckAccountAction(accountRepo)


def get_create_account_action(uow: UowDep, accountRepo: AccountRepoDep, numberGenerator: AccountNumberGeneratorDep) -> CreateAccountAction:
    return CreateAccountAction(uow, accountRepo, numberGenerator)


CheckAccountActionDep = Annotated[CheckAccountAction, Depends(get_check_account_action)]
CreateAccountActionDep = Annotated[CreateAccountAction, Depends(get_create_account_action)]


def get_list_accounts_action(accountRepo: AccountRepoDep) -> ListAccountsAction:
    return ListAccountsAction(accountRepo)


ListAccountsActionDep = Annotated[ListAccountsAction, Depends(get_list_accounts_action)]


def get_get_account_action(accountRepo: AccountRepoDep) -> GetAccountAction:
    return GetAccountAction(accountRepo)


def get_check_account_status_action(transition: AccountStatusTransitionDep) -> CheckAccountStatusAction:
    return CheckAccountStatusAction(transition)


def get_change_account_status_action(uow: UowDep) -> ChangeAccountStatusAction:
    return ChangeAccountStatusAction(uow)


GetAccountActionDep = Annotated[GetAccountAction, Depends(get_get_account_action)]
CheckAccountStatusActionDep = Annotated[CheckAccountStatusAction, Depends(get_check_account_status_action)]
ChangeAccountStatusActionDep = Annotated[ChangeAccountStatusAction, Depends(get_change_account_status_action)]
