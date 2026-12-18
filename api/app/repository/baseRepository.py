from typing import Generic, TypeVar
from uuid import UUID

from sqlalchemy import select
from app.core.database import Base
from sqlalchemy.orm import Session


T = TypeVar('T', bound=Base)

class BaseRepository(Generic[T]):
    model : type[T]
    
    def __init__(self, session : Session):
        self.session = session
    
    def get(self, id: UUID) -> T | None:
        return self.session.get(self.model, id)
    
    def add(self, entity: T) -> T:
        self.session.add(entity)
        self.session.flush()
        return entity
    
    def list(self) -> list[T]:
        return list(self.session.scalars(select(self.model)).all())