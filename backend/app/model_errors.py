from groq import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    RateLimitError,
)


def model_error_message(error: Exception) -> str:
    if isinstance(error, AuthenticationError):
        return "Groq rejected the API key. Check the backend's GROQ_API_KEY setting."
    if isinstance(error, RateLimitError):
        return "Groq's rate limit or quota was reached. Check your Groq usage limits and try again."
    if isinstance(error, APIConnectionError):
        return "The backend could not connect to Groq. Please try again."
    if isinstance(error, APIStatusError):
        return f"Groq returned HTTP {error.status_code}. Check the model configuration."
    return "The model could not respond. Please try again or check the backend logs."
