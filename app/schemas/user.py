from pydantic import BaseModel


class UserPublic(BaseModel):
    """Публичная схема пользователя (без пароля и хеша)."""

    model_config = {"from_attributes": True}

    id: int
    email: str
    role: str
