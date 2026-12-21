from decimal import Decimal
from app.exceptions.commonExceptions import BusinessRuleException


class InvalidAmountException(BusinessRuleException):
    code = 'INVALID_AMOUNT'
    def __init__(self, amount: Decimal):
        super().__init__('Amount must be greater than zero', {'amount': str(amount)})
