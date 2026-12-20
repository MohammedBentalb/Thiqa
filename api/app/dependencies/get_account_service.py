from typing import Annotated
from fastapi import Depends
from app.dependencies.get_actions import (ChangeAccountStatusActionDep, CheckAccountActionDep, CheckAccountStatusActionDep,
                                          CheckRoleActionDep, CheckStatusActionDep, CreateAccountActionDep,
                                          GetAccountActionDep, GetUserActionDep, ListAccountsActionDep)
from app.services.accountService import AccountService


def get_account_service(getUser: GetUserActionDep, checkRole: CheckRoleActionDep, checkStatus: CheckStatusActionDep,
                        checkAccount: CheckAccountActionDep, createAccount: CreateAccountActionDep,
                        listAccounts: ListAccountsActionDep, getAccount: GetAccountActionDep,
                        checkAccountStatus: CheckAccountStatusActionDep,
                        changeAccountStatus: ChangeAccountStatusActionDep) -> AccountService:
    return AccountService(getUser, checkRole, checkStatus, checkAccount, createAccount, listAccounts,
                          getAccount, checkAccountStatus, changeAccountStatus)


AccountServiceDep = Annotated[AccountService, Depends(get_account_service)]
