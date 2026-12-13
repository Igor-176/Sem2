from werkzeug.security import generate_password_hash, check_password_hash
from app.domain.entities import User
from app.domain.protocols import UserRepositoryProtocol

class AuthService:
    def __init__(self, user_repo: UserRepositoryProtocol):
        self.user_repo = user_repo

    def register(self, username: str, password: str) -> User:
        if self.user_repo.get_by_username(username):
            raise ValueError("Пользователь уже существует")
        hashed = generate_password_hash(password)
        return self.user_repo.create(User(id=None, username=username, hashed_password=hashed, created_at=None))

    def login(self, username: str, password: str) -> User:
        user = self.user_repo.get_by_username(username)
        if not user or not check_password_hash(user.hashed_password, password):
            raise ValueError("Неверное имя пользователя или пароль")
        return user