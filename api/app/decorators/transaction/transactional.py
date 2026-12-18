from functools import wraps


def transactional(func):
    @wraps(func)
    def wrapper(self, *args, **kwargs):
        try:
            result = func(self, *args, **kwargs)
            self.uow.commit()
            return result
        except Exception:
            self.uow.rollback()
            raise
    return wrapper
