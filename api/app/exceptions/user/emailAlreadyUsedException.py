from app.exceptions.commonExceptions import ConflictException


class EmailAlreadyUsedException(ConflictException):
    code = 'EMAIL_ALREADY_USED'
    def __init__(self, email: str):
        super().__init__('This email is already in use', {'email': email})
