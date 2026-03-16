from app.core.errors import ConflictError, NotFoundError, UnauthorizedError
from app.core.security import create_access_token, hash_password, verify_password
from app.db.models import User
from app.repositories.users import UserRepository


class AuthUseCase:
    """Бизнес-логика аутентификации: регистрация, логин, получение профиля."""

    def __init__(self, user_repo: UserRepository):
        self._user_repo = user_repo

    async def register(self, email: str, password: str) -> User:
        """Регистрирует нового пользователя.

        Raises:
            ConflictError: Если email уже занят.
        """
        existing = await self._user_repo.get_by_email(email)
        if existing:
            raise ConflictError("Email already registered")
        hashed = hash_password(password)
        return await self._user_repo.create(email=email, password_hash=hashed)

    async def login(self, email: str, password: str) -> str:
        """Аутентифицирует пользователя и возвращает JWT-токен.

        Raises:
            UnauthorizedError: Если email не найден или пароль неверен.
        """
        user = await self._user_repo.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise UnauthorizedError("Invalid email or password")
        return create_access_token(sub=user.id, role=user.role)

    async def get_profile(self, user_id: int) -> User:
        """Возвращает профиль пользователя по id.

        Raises:
            NotFoundError: Если пользователь не найден.
        """
        user = await self._user_repo.get_by_id(user_id)
        if not user:
            raise NotFoundError("User not found")
        return user
