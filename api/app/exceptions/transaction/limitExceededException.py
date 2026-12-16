from decimal import Decimal
from app.exceptions.commonExceptions import BusinessRuleException


class LimitExceededException(BusinessRuleException):
    code = 'LIMIT_EXCEEDED'
    def __init__(self, limit: Decimal, kind: str):
        super().__init__(f'Limit exceeded: {kind} limit is {limit} MAD', {'limit': str(limit), 'kind': kind})
