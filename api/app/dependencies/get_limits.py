from typing import Annotated
from fastapi import Depends
from app.helpers.limits import WithdrawalLimits


def get_withdrawal_limits() -> WithdrawalLimits:
    return WithdrawalLimits()


WithdrawalLimitsDep = Annotated[WithdrawalLimits, Depends(get_withdrawal_limits)]
