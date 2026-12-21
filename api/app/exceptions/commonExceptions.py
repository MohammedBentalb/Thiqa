from app.exceptions.DBMSException import DBMSException


class NotFoundException(DBMSException):
    status_code, code = 404, 'NOT_FOUND'


class ConflictException(DBMSException):
    status_code, code = 409, 'CONFLICT'


class BusinessRuleException(DBMSException):
    status_code, code = 422, 'BUSINESS_RULE_VIOLATION'


class ForbiddenException(DBMSException):
    status_code, code = 403, 'FORBIDDEN'


class InvalidStatusTransitionException(BusinessRuleException):
    status_code, code = 422, 'INVALID_STATUS_TRANSITION'
    def __init__(self, current: str, target: str):
        super().__init__(f'Cannot change status from {current} to {target}', {'from': current, 'to': target})
