class ChatBotError(Exception):
    """Base exception for the SDK."""
    pass


class AuthenticationError(ChatBotError):
    pass


class ValidationError(ChatBotError):
    pass


class RateLimitError(ChatBotError):
    pass


class ApiError(ChatBotError):
    pass


class NetworkError(ChatBotError):
    pass


class ChatCreationError(ChatBotError):
    pass