from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Query
from app.dependencies.services.get_account_service import AccountServiceDep
from app.schemas.accountSchemas import AccountCreate, AccountFilters, AccountRead, AccountStatusUpdate
from app.schemas.pageSchemas import Page

router = APIRouter(prefix='/accounts', tags=['accounts'])


@router.post('', response_model=AccountRead, status_code=201, summary='Open an account for a client')
def create_account(body: AccountCreate, service: AccountServiceDep):
    return service.create_account(body)


@router.get('', response_model=Page[AccountRead], summary='Search, filter and paginate accounts')
def list_accounts(filters: Annotated[AccountFilters, Query()], service: AccountServiceDep):
    return service.list_accounts(filters)


@router.get('/{account_id}', response_model=AccountRead, summary='Get one account')
def get_account(account_id: UUID, service: AccountServiceDep):
    return service.get_account(account_id)


@router.patch('/{account_id}/status', response_model=AccountRead, summary='Block or unblock an account')
def change_account_status(account_id: UUID, body: AccountStatusUpdate, service: AccountServiceDep):
    return service.change_status(account_id, body)
