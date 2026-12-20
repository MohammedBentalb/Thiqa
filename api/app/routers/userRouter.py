from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Query
from app.dependencies.services.get_user_service import UserServiceDep
from app.schemas.pageSchemas import Page
from app.schemas.userSchemas import UserCreate, UserFilters, UserRead, UserStatusUpdate, UserUpdate

router = APIRouter(prefix='/users', tags=['users'])

@router.post('', response_model=UserRead, status_code=201, summary='Create a client or a manager')
def create_user(body: UserCreate, service: UserServiceDep):
    return service.create(body)


@router.get('', response_model=Page[UserRead], summary='Search, filter and paginate users')
def list_users(filters: Annotated[UserFilters, Query()], service: UserServiceDep):
    return service.list(filters)


@router.get('/{user_id}', response_model=UserRead, summary='Get one user')
def get_user(user_id: UUID, service: UserServiceDep):
    return service.get(user_id)   


@router.patch('/{user_id}', response_model=UserRead, summary='Edit the name of a user')
def update_user(user_id: UUID, body: UserUpdate, service: UserServiceDep):
    return service.update(user_id, body)


@router.patch('/{user_id}/status', response_model=UserRead, summary='Block or unblock a user')
def change_user_status(user_id: UUID, body: UserStatusUpdate, service: UserServiceDep):
    return service.change_status(user_id, body)