from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError,
)


def model_error_message(error: Exception) -> str:
    if isinstance(error, AuthenticationError):
        return (
            "OpenAI rejected the API key. Check the backend's OPENAI_API_KEY setting."
        )
    if isinstance(error, RateLimitError):
        return "OpenAI's rate limit or quota was reached. Check your OpenAI usage and billing, then try again."
    if isinstance(error, APIConnectionError):
        return "The backend could not connect to OpenAI. Please try again."
    if isinstance(error, APIStatusError):
        return f"OpenAI returned HTTP {error.status_code}. Please check the model configuration."
    return "The model could not respond. Please try again or check the backend logs."
