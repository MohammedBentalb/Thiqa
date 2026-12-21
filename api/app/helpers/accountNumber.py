import secrets


class AccountNumberGenerator:
    def generate(self) -> str:
        return f'ACC{secrets.randbelow(10 ** 16):016d}'
