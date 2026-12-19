from uuid import UUID
from sqlalchemy import func, select
from app.modules.assignment import Assignment
from app.repository.baseRepository import BaseRepository

SORTABLE = {'id': Assignment.id, 'assigned_at': Assignment.assigned_at}


class AssignmentRepository(BaseRepository[Assignment]):
    model = Assignment

    def get_by_client(self, client_id: UUID) -> Assignment | None:
        return self.session.scalar(select(Assignment).where(Assignment.client_id == client_id))

    def search(self, manager_id: UUID | None, client_id: UUID | None, sort: str,
               limit: int, offset: int) -> tuple[list[Assignment], int]:
        filters = []
        if manager_id:
            filters.append(Assignment.manager_id == manager_id)
        if client_id:
            filters.append(Assignment.client_id == client_id)
        column = SORTABLE.get(sort.lstrip('-'), Assignment.assigned_at)
        descending = sort.startswith('-')
        order = column.desc() if descending else column.asc()
        tie = Assignment.id.desc() if descending else Assignment.id.asc()
        query = select(Assignment).where(*filters).order_by(order, tie).limit(limit).offset(offset)
        total = self.session.scalar(select(func.count()).select_from(Assignment).where(*filters))
        return list(self.session.scalars(query)), total
