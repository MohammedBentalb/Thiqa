from app.exceptions.commonExceptions import ConflictException


class AccountAlreadyExistsException(ConflictException):
    code = 'ACCOUNT_ALREADY_EXISTS'
    def __init__(self, type: str):
        super().__init__(f'A {type} account already exists', {'type': type})
