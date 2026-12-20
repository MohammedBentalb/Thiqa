from uuid import UUID
from sqlalchemy import func, or_, select
from app.enums.accountStatusEnum import AccountStatusEnum
from app.enums.accountTypeEnum import AccountTypeEnum
from app.modules.account import Account
from app.modules.user import User
from app.repository.baseRepository import BaseRepository

SORTABLE = {'id': Account.id, 'account_number': Account.account_number, 'balance': Account.balance, 'opened_at': Account.opened_at}


class AccountRepository(BaseRepository[Account]):
    model = Account

    def get_by_user_and_type(self, user_id: UUID, type: AccountTypeEnum) -> Account | None:
        return self.session.scalar(select(Account).where(Account.user_id == user_id, Account.type == type))

    def get_by_number(self, account_number: str) -> Account | None:
        return self.session.scalar(select(Account).where(Account.account_number == account_number))

    def search(self, q: str | None, type: AccountTypeEnum | None, status: AccountStatusEnum | None, user_id: UUID | None,
               sort: str, limit: int, offset: int) -> tuple[list[Account], int]:
        filters = []
        if q:
            like = f'%{q}%'
            filters.append(or_(Account.account_number.ilike(like),
                               Account.user.has(or_(User.name.ilike(like), User.family_name.ilike(like), User.email.ilike(like)))))
        if type:
            filters.append(Account.type == type)
        if status:
            filters.append(Account.status == status)
        if user_id:
            filters.append(Account.user_id == user_id)
        column = SORTABLE.get(sort.lstrip('-'), Account.opened_at)
        descending = sort.startswith('-')
        order = column.desc() if descending else column.asc()
        tie = Account.id.desc() if descending else Account.id.asc()
        query = select(Account).where(*filters).order_by(order, tie).limit(limit).offset(offset)
        total = self.session.scalar(select(func.count()).select_from(Account).where(*filters))
        return list(self.session.scalars(query)), total

    def get_for_update(self, id: UUID) -> Account | None:
        query = select(Account).where(Account.id == id).with_for_update(of=Account).execution_options(populate_existing=True)
        return self.session.scalar(query)
