from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.security import decode_access_token
from app.db.session import AsyncSessionLocal
from app.repositories.chat_messages import ChatMessageRepository
from app.repositories.users import UserRepository
from app.services.openrouter_client import OpenRouterClient
from app.usecases.auth import AuthUseCase
from app.usecases.chat import ChatUseCase

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Предоставляет асинхронную сессию БД для одного запроса."""
    async with AsyncSessionLocal() as session:
        yield session


async def get_user_repo(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> UserRepository:
    """Создаёт экземпляр UserRepository с текущей сессией."""
    return UserRepository(session)


async def get_message_repo(
    session: Annotated[AsyncSession, Depends(get_session)],
) -> ChatMessageRepository:
    """Создаёт экземпляр ChatMessageRepository с текущей сессией."""
    return ChatMessageRepository(session)


async def get_auth_usecase(
    user_repo: Annotated[UserRepository, Depends(get_user_repo)],
) -> AuthUseCase:
    """Создаёт экземпляр AuthUseCase."""
    return AuthUseCase(user_repo)


async def get_chat_usecase(
    message_repo: Annotated[ChatMessageRepository, Depends(get_message_repo)],
) -> ChatUseCase:
    """Создаёт экземпляр ChatUseCase с репозиторием и клиентом OpenRouter."""
    return ChatUseCase(message_repo, OpenRouterClient())


async def get_current_user_id(
    token: Annotated[str, Depends(oauth2_scheme)],
) -> int:
    """Извлекает user_id из JWT-токена. Возвращает HTTP 401 при невалидном токене."""
    try:
        payload = decode_access_token(token)
        user_id = int(payload["sub"])
    except (ValueError, KeyError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user_id
