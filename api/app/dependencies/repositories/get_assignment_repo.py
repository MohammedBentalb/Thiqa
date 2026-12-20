from typing import Annotated
from fastapi import Depends
from app.dependencies.get_session import SessionDep
from app.repository.assignmentRepository import AssignmentRepository


def get_assignment_repo(session: SessionDep) -> AssignmentRepository:
    return AssignmentRepository(session)


AssignmentRepoDep = Annotated[AssignmentRepository, Depends(get_assignment_repo)]
