from typing import Annotated
from uuid import UUID
from fastapi import APIRouter, Query
from app.dependencies.services.get_assignment_service import AssignmentServiceDep
from app.schemas.assignmentSchemas import AssignmentCreate, AssignmentFilters, AssignmentRead, AssignmentUpdate
from app.schemas.pageSchemas import Page

router = APIRouter(prefix='/assignments', tags=['assignments'])


@router.post('', response_model=AssignmentRead, status_code=201, summary='Assign a client to a manager')
def create_assignment(body: AssignmentCreate, service: AssignmentServiceDep):
    return service.create_assignment(body)


@router.patch('/{client_id}', response_model=AssignmentRead, summary='Reassign a client to another manager')
def reassign_client(client_id: UUID, body: AssignmentUpdate, service: AssignmentServiceDep):
    return service.reassign_client(client_id, body)


@router.get('', response_model=Page[AssignmentRead], summary='Filter and paginate assignments')
def list_assignments(filters: Annotated[AssignmentFilters, Query()], service: AssignmentServiceDep):
    return service.list_assignments(filters)
