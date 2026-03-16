from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import ChatMessage


class ChatMessageRepository:
    """Репозиторий для доступа к таблице сообщений чата."""

    def __init__(self, session: AsyncSession):
        self._session = session

    async def add(self, user_id: int, role: str, content: str) -> ChatMessage:
        """Добавляет сообщение в историю чата."""
        message = ChatMessage(user_id=user_id, role=role, content=content)
        self._session.add(message)
        await self._session.commit()
        await self._session.refresh(message)
        return message

    async def get_last_n(self, user_id: int, n: int) -> list[ChatMessage]:
        """Возвращает последние n сообщений пользователя в хронологическом порядке."""
        result = await self._session.execute(
            select(ChatMessage)
            .where(ChatMessage.user_id == user_id)
            .order_by(ChatMessage.created_at.desc())
            .limit(n)
        )
        messages = list(result.scalars().all())
        messages.reverse()
        return messages

    async def delete_all(self, user_id: int) -> None:
        """Удаляет всю историю сообщений пользователя."""
        await self._session.execute(
            delete(ChatMessage).where(ChatMessage.user_id == user_id)
        )
        await self._session.commit()
