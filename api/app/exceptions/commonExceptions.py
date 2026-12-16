from app.exceptions.DBMSException import DBMSException


class NotFoundException(DBMSException):
    status_code, code = 404, 'NOT_FOUND'


class ConflictException(DBMSException):
    status_code, code = 409, 'CONFLICT'


class BusinessRuleException(DBMSException):
    status_code, code = 422, 'BUSINESS_RULE_VIOLATION'


class ForbiddenException(DBMSException):
    status_code, code = 403, 'FORBIDDEN'
