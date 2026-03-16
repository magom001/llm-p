from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    """Схема запроса на регистрацию пользователя."""

    email: EmailStr
    password: str = Field(..., min_length=6, max_length=128)


class TokenResponse(BaseModel):
    """Схема ответа с JWT access-токеном."""

    access_token: str
    token_type: str = "bearer"
