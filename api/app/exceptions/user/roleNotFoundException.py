from app.exceptions.commonExceptions import NotFoundException


class RoleNotFoundException(NotFoundException):
    code = 'ROLE_NOT_FOUND'
    def __init__(self, name: str):
        super().__init__(f'Role {name} not found', {'name': name})
