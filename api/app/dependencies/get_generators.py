from typing import Annotated
from fastapi import Depends
from app.helpers.accountNumber import AccountNumberGenerator


def get_account_number_generator() -> AccountNumberGenerator:
    return AccountNumberGenerator()


AccountNumberGeneratorDep = Annotated[AccountNumberGenerator, Depends(get_account_number_generator)]
