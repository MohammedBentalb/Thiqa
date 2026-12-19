from datetime import datetime
from uuid import UUID
from pydantic import BaseModel, Field
from app.schemas.userSchemas import UserRead


class AssignmentCreate(BaseModel):
    client_id: UUID
    manager_id: UUID


class AssignmentUpdate(BaseModel):
    manager_id: UUID


class AssignmentRead(BaseModel):
    id: UUID
    client: UserRead
    manager: UserRead
    assigned_at: datetime


class AssignmentFilters(BaseModel):
    page: int = Field(default=1, ge=1)
    size: int = Field(default=20, ge=1, le=100)
    manager_id: UUID | None = None
    client_id: UUID | None = None
    sort: str = '-assigned_at'
