import uuid

from app.enums.userStatusEnum import UserStatusEnum
from app.modules.Role import Role
from app.core.database import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
import sqlalchemy as sa


class User(Base):
    
    __tablename__ = 'users'
    
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid7)
    name : Mapped[str] = mapped_column(sa.String(100))
    family_name : Mapped[str] = mapped_column(sa.String(100))
    email : Mapped[str] = mapped_column(sa.String(250), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(sa.String(250))
    status : Mapped[UserStatusEnum] = mapped_column(sa.Enum(UserStatusEnum, name="user_status"), default=UserStatusEnum.ACTIVE)
    role_id : Mapped[uuid.UUID] = mapped_column(sa.ForeignKey('roles.id'))
    
    role : Mapped[Role] = relationship(lazy='joined')