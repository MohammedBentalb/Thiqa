from app.core.security import hashPassword
from app.core.uow import UnitOfWork
from app.decorators.transaction.transactional import transactional
from app.exceptions.user.emailAlreadyUsedException import EmailAlreadyUsedException
from app.exceptions.user.roleNotFoundException import RoleNotFoundException
from app.mappers.userMapper import toUserRead
from app.modules.user import User
from app.repository.roleRepository import RoleRepository
from app.repository.userRepository import UserRepository
from app.schemas.userSchemas import UserCreate, UserRead


class CreateUserAction:
    def __init__(self, uow: UnitOfWork, userRepo: UserRepository, roleRepo: RoleRepository):
        self.uow = uow
        self.userRepo = userRepo
        self.roleRepo = roleRepo

    @transactional
    def execute(self, data: UserCreate) -> UserRead:
        email = data.email.lower()
        if self.userRepo.get_by_email(email) is not None:
            raise EmailAlreadyUsedException(email)
        role = self.roleRepo.get_by_name(data.role)
        if role is None:
            raise RoleNotFoundException(data.role.value)
        user = User(name=data.name, family_name=data.family_name, email=email, password_hash=hashPassword(data.password), role=role)
        self.userRepo.add(user)
        return toUserRead(user)
