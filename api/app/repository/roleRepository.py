from sqlalchemy import select
from app.enums.roleTypeEnum import RoleTypeEnum
from app.modules.Role import Role
from app.repository.baseRepository import BaseRepository


class RoleRepository(BaseRepository[Role]):
    model = Role

    def get_by_name(self, name: RoleTypeEnum) -> Role | None:
        return self.session.scalar(select(Role).where(Role.name == name))
