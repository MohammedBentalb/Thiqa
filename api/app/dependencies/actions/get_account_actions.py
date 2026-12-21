from typing import Annotated
from fastapi import Depends
from app.actions.account.changeAccountStatusAction import ChangeAccountStatusAction
from app.actions.account.checkAccountActiveAction import CheckAccountActiveAction
from app.actions.account.checkAccountAction import CheckAccountAction
from app.actions.account.checkAccountStatusAction import CheckAccountStatusAction
from app.actions.account.checkFundsAction import CheckFundsAction
from app.actions.account.createAccountAction import CreateAccountAction
from app.actions.account.getAccountAction import GetAccountAction
from app.actions.account.getAccountForUpdateAction import GetAccountForUpdateAction
from app.actions.account.listAccountsAction import ListAccountsAction
from app.dependencies.get_generators import AccountNumberGeneratorDep
from app.dependencies.get_transitions import AccountStatusTransitionDep
from app.dependencies.get_uow import UowDep
from app.dependencies.repositories.get_account_repo import AccountRepoDep


def get_check_account_action(accountRepo: AccountRepoDep) -> CheckAccountAction:
    return CheckAccountAction(accountRepo)


def get_create_account_action(uow: UowDep, accountRepo: AccountRepoDep, numberGenerator: AccountNumberGeneratorDep) -> CreateAccountAction:
    return CreateAccountAction(uow, accountRepo, numberGenerator)


def get_list_accounts_action(accountRepo: AccountRepoDep) -> ListAccountsAction:
    return ListAccountsAction(accountRepo)


def get_get_account_action(accountRepo: AccountRepoDep) -> GetAccountAction:
    return GetAccountAction(accountRepo)


def get_check_account_status_action(transition: AccountStatusTransitionDep) -> CheckAccountStatusAction:
    return CheckAccountStatusAction(transition)


def get_change_account_status_action(uow: UowDep) -> ChangeAccountStatusAction:
    return ChangeAccountStatusAction(uow)


def get_get_account_for_update_action(accountRepo: AccountRepoDep) -> GetAccountForUpdateAction:
    return GetAccountForUpdateAction(accountRepo)


def get_check_account_active_action() -> CheckAccountActiveAction:
    return CheckAccountActiveAction()


def get_check_funds_action() -> CheckFundsAction:
    return CheckFundsAction()


CheckAccountActionDep = Annotated[CheckAccountAction, Depends(get_check_account_action)]
CreateAccountActionDep = Annotated[CreateAccountAction, Depends(get_create_account_action)]
ListAccountsActionDep = Annotated[ListAccountsAction, Depends(get_list_accounts_action)]
GetAccountActionDep = Annotated[GetAccountAction, Depends(get_get_account_action)]
CheckAccountStatusActionDep = Annotated[CheckAccountStatusAction, Depends(get_check_account_status_action)]
ChangeAccountStatusActionDep = Annotated[ChangeAccountStatusAction, Depends(get_change_account_status_action)]
GetAccountForUpdateActionDep = Annotated[GetAccountForUpdateAction, Depends(get_get_account_for_update_action)]
CheckAccountActiveActionDep = Annotated[CheckAccountActiveAction, Depends(get_check_account_active_action)]
CheckFundsActionDep = Annotated[CheckFundsAction, Depends(get_check_funds_action)]
