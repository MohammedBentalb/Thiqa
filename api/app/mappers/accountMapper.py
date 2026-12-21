from math import ceil
from app.mappers.userMapper import toUserRead
from app.modules.account import Account
from app.schemas.accountSchemas import AccountRead
from app.schemas.pageSchemas import Page


def toAccountRead(account: Account) -> AccountRead:
    return AccountRead(id=account.id, account_number=account.account_number, balance=account.balance, type=account.type,
                       status=account.status, opened_at=account.opened_at, user=toUserRead(account.user))


def toAccountPage(accounts: list[Account], total: int, page: int, size: int) -> Page[AccountRead]:
    return Page[AccountRead](items=[toAccountRead(account) for account in accounts], total=total, page=page, size=size,
                             pages=ceil(total / size))
