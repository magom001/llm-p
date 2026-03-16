from app.db.models import ChatMessage
from app.repositories.chat_messages import ChatMessageRepository
from app.services.openrouter_client import OpenRouterClient


class ChatUseCase:
    """Бизнес-логика чата: отправка запросов к LLM, управление историей."""

    def __init__(
        self, message_repo: ChatMessageRepository, llm_client: OpenRouterClient
    ):
        self._message_repo = message_repo
        self._llm_client = llm_client

    async def ask(
        self,
        user_id: int,
        prompt: str,
        system: str | None = None,
        max_history: int = 10,
        temperature: float = 0.7,
    ) -> str:
        """Формирует контекст из истории, отправляет запрос в LLM и сохраняет диалог."""
        messages: list[dict[str, str]] = []

        if system:
            messages.append({"role": "system", "content": system})

        history = await self._message_repo.get_last_n(user_id, max_history)
        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})

        messages.append({"role": "user", "content": prompt})

        await self._message_repo.add(user_id=user_id, role="user", content=prompt)

        answer = await self._llm_client.chat(messages, temperature=temperature)

        await self._message_repo.add(user_id=user_id, role="assistant", content=answer)

        return answer

    async def get_history(self, user_id: int, limit: int = 50) -> list[ChatMessage]:
        """Возвращает историю сообщений пользователя."""
        return await self._message_repo.get_last_n(user_id, limit)

    async def clear_history(self, user_id: int) -> None:
        """Удаляет всю историю сообщений пользователя."""
        await self._message_repo.delete_all(user_id)
