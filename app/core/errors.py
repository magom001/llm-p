class AppError(Exception):
    """Базовое исключение приложения."""

    def __init__(self, detail: str = "Application error"):
        self.detail = detail
        super().__init__(self.detail)


class ConflictError(AppError):
    """Ресурс уже существует (например, дублирующийся email)."""

    def __init__(self, detail: str = "Resource already exists"):
        super().__init__(detail)


class UnauthorizedError(AppError):
    """Ошибка аутентификации (неверный пароль или отсутствие токена)."""

    def __init__(self, detail: str = "Unauthorized"):
        super().__init__(detail)


class ForbiddenError(AppError):
    """Недостаточно прав для выполнения операции."""

    def __init__(self, detail: str = "Forbidden"):
        super().__init__(detail)


class NotFoundError(AppError):
    """Запрашиваемый ресурс не найден."""

    def __init__(self, detail: str = "Not found"):
        super().__init__(detail)


class ExternalServiceError(AppError):
    """Ошибка при обращении к внешнему сервису (например, OpenRouter)."""

    def __init__(self, detail: str = "External service error"):
        super().__init__(detail)
