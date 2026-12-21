from pwdlib import PasswordHash

passwordHash = PasswordHash.recommended()


def hashPassword(password: str) -> str:
    return passwordHash.hash(password)


def verifyPassword(password: str, hashed: str) -> bool:
    return passwordHash.verify(password, hashed)
