from sqlalchemy import func, or_, select
from sqlalchemy.orm import joinedload
from app.enums.roleTypeEnum import RoleTypeEnum
from app.enums.userStatusEnum import UserStatusEnum
from app.modules.Role import Role
from app.modules.user import User
from app.repository.baseRepository import BaseRepository

SORTABLE = {'id': User.id, 'name': User.name, 'family_name': User.family_name, 'email': User.email}


class UserRepository(BaseRepository[User]):
    model = User

    def get_by_email(self, email: str) -> User | None:
        return self.session.scalar(select(User).where(User.email == email))

    def search(self, q: str | None, role: RoleTypeEnum | None, status: UserStatusEnum | None,
               sort: str, limit: int, offset: int) -> tuple[list[User], int]:
        filters = []
        if q:
            like = f'%{q}%'
            filters.append(or_(User.name.ilike(like), User.family_name.ilike(like), User.email.ilike(like)))
        if role:
            filters.append(User.role.has(Role.name == role))
        if status:
            filters.append(User.status == status)
        column = SORTABLE.get(sort.lstrip('-'), User.id)
        order = column.desc() if sort.startswith('-') else column.asc()
        query = select(User).options(joinedload(User.role)).where(*filters).order_by(order, User.id).limit(limit).offset(offset)
        total = self.session.scalar(select(func.count()).select_from(User).where(*filters))
        return list(self.session.scalars(query)), total
