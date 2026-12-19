from datetime import datetime
import uuid

from app.core.database import Base
from app.modules.user import User
from sqlalchemy.orm import Mapped, mapped_column, relationship
import sqlalchemy as sa


class Assignment(Base):
    __tablename__ = "assignments"

    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid7)
    client_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("users.id"), unique=True)
    manager_id: Mapped[uuid.UUID] = mapped_column(sa.ForeignKey("users.id"), index=True)
    assigned_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True), server_default=sa.func.now())

    client: Mapped[User] = relationship(foreign_keys=[client_id], lazy='joined')
    manager: Mapped[User] = relationship(foreign_keys=[manager_id], lazy='joined')
