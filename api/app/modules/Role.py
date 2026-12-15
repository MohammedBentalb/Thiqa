
import uuid
import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column
from app.core.database import Base
from app.enums.roleTypeEnum import RoleTypeEnum

class Role(Base):
    __tablename__ = "roles"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid7)
    name : Mapped[RoleTypeEnum] = mapped_column(sa.Enum(RoleTypeEnum, name='role_name'), unique=True)