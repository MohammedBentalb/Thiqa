import logging
from datetime import datetime, timezone

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.decorators.logs.loggableError import loggableError
from app.exceptions.DBMSException import DBMSException


class ExceptionHandlers:
    @staticmethod
    def _error(status: int, code: str, message: str, request: Request, details: dict | None = None):
        return JSONResponse(status_code=status, content={
            'status': status,
            'code': code,
            'message': message,
            'details': details or {},
            'path': request.url.path,
            'timestamp': datetime.now(timezone.utc).isoformat(),
        })

    @loggableError('errors.log')
    def dbms(self, request: Request, exc: DBMSException):
        return self._error(exc.status_code, exc.code, exc.message, request, exc.details)

    def validation(self, request: Request, exc: RequestValidationError):
        errors = [{'field': '.'.join(map(str, e['loc'][1:])), 'message': e['msg']} for e in exc.errors()]
        return self._error(422, 'VALIDATION_ERROR', 'Invalid data', request, {'errors': errors})

    def http(self, request: Request, exc: StarletteHTTPException):
        return self._error(exc.status_code, 'HTTP_ERROR', str(exc.detail), request)
    
    @loggableError('errors.log', logging.ERROR)
    def integrity(self, request: Request, exc: IntegrityError):
        return self._error(409, 'INTEGRITY_ERROR', 'Conflict with existing data', request)

    @loggableError('errors.log', logging.ERROR, True)
    def unhandled(self, request: Request, exc: Exception):
        return self._error(500, 'INTERNAL_ERROR', 'Internal server error', request)

    def register(self, app: FastAPI):
        app.add_exception_handler(DBMSException, self.dbms)
        app.add_exception_handler(RequestValidationError, self.validation)
        app.add_exception_handler(StarletteHTTPException, self.http)
        app.add_exception_handler(IntegrityError, self.integrity)
        app.add_exception_handler(Exception, self.unhandled)
