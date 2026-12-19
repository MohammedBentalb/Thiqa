from datetime import datetime
from uuid import UUID
from pydantic import BaseModel


class AssignmentCreate(BaseModel):
    client_id: UUID
    manager_id: UUID


class AssignmentRead(BaseModel):
    id: UUID
    client_id: UUID
    manager_id: UUID
    assigned_at: datetime
