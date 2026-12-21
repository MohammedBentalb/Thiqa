from app.exceptions.commonExceptions import BusinessRuleException


class SameAccountTransferException(BusinessRuleException):
    code = 'SAME_ACCOUNT_TRANSFER'
    message = 'Source and destination accounts must be different'
