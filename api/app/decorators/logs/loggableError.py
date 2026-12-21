import logging
from functools import wraps
from fastapi import Request
from app.decorators.logs.fileLogger import fileLogger


def loggableError(file: str, level: int = logging.WARNING, traceback: bool = False):
    def decorator(handler):
        @wraps(handler)
        def wrapper(self, request: Request, exc: Exception):
            details = getattr(exc, 'orig', None) or getattr(exc, 'message', type(exc).__name__)
            fileLogger(file).log(level, '%s : %s : %s', request.method, request.url.path, details, exc_info=exc if traceback else None)
            return handler(self, request, exc)
        return wrapper
    return decorator
