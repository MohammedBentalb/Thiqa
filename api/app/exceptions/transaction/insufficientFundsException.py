from decimal import Decimal
from app.exceptions.commonExceptions import BusinessRuleException


class InsufficientFundsException(BusinessRuleException):
    code = 'INSUFFICIENT_FUNDS'
    def __init__(self, balance: Decimal, amount: Decimal):
        super().__init__('Insufficient funds', {'balance': str(balance), 'amount': str(amount)})
