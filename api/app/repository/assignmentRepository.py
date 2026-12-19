from uuid import UUID
from sqlalchemy import select
from app.modules.assignment import Assignment
from app.repository.baseRepository import BaseRepository


class AssignmentRepository(BaseRepository[Assignment]):
    model = Assignment

    def get_by_client(self, client_id: UUID) -> Assignment | None:
        return self.session.scalar(select(Assignment).where(Assignment.client_id == client_id))
