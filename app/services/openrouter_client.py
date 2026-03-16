import httpx

from app.core.config import settings
from app.core.errors import ExternalServiceError


class OpenRouterClient:
    """HTTP-клиент для взаимодействия с OpenRouter LLM API."""

    def __init__(self) -> None:
        self._base_url = settings.openrouter_base_url
        self._headers = {
            "Authorization": f"Bearer {settings.openrouter_api_key}",
            "HTTP-Referer": settings.openrouter_site_url,
            "X-Title": settings.openrouter_app_name,
            "Content-Type": "application/json",
        }
        self._model = settings.openrouter_model

    async def chat(
        self, messages: list[dict[str, str]], temperature: float = 0.7
    ) -> str:
        """Отправляет список сообщений в LLM и возвращает текст ответа.

        Raises:
            ExternalServiceError: Если OpenRouter вернул ошибку или неожиданный формат.
        """
        payload = {
            "model": self._model,
            "messages": messages,
            "temperature": temperature,
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self._base_url}/chat/completions",
                headers=self._headers,
                json=payload,
                timeout=60.0,
            )

        if response.status_code != 200:
            raise ExternalServiceError(
                f"OpenRouter returned status {response.status_code}: {response.text}"
            )

        data = response.json()
        try:
            return data["choices"][0]["message"]["content"]
        except (KeyError, IndexError) as exc:
            raise ExternalServiceError(
                f"Unexpected OpenRouter response format: {data}"
            ) from exc
