from dataclasses import dataclass
from decimal import Decimal
from app.enums.accountTypeEnum import AccountTypeEnum


@dataclass(frozen=True)
class WithdrawalLimit:
    per_operation: Decimal
    per_day: Decimal


class WithdrawalLimits:
    limits = {
        AccountTypeEnum.CHECKING: WithdrawalLimit(Decimal('2000'), Decimal('5000')),
        AccountTypeEnum.SAVINGS: WithdrawalLimit(Decimal('500'), Decimal('1000')),
    }

    def of(self, type: AccountTypeEnum) -> WithdrawalLimit:
        return self.limits[type]
