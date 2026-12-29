from typing import Literal
from pydantic import BaseModel, Field

Tone = Literal[
    "professional", "casual", "sarcastic", "technical", "eli5", "sad", "custom"
]


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=20000)


class ChatRequest(BaseModel):
    messages: list[Message] = Field(min_length=1, max_length=100)
    tone: Tone = "professional"
    custom_instruction: str = Field(default="", max_length=2000)
    temperature: float = Field(default=0.7, ge=0, le=2)
    length: Literal["short", "medium", "long"] = "medium"
