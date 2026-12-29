import asyncio
import os
import re
from collections.abc import AsyncIterator

from .mock_responder import mock_reply
from .schemas import ChatRequest
from .tones import build_system_prompt


def mock_mode_enabled() -> bool:
    return os.getenv("MOCK_MODE", "false").lower() == "true"


def init_chat_model(temperature: float = 0.7):
    from langchain_groq import ChatGroq

    return ChatGroq(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"),
        temperature=temperature,
        max_retries=1,
    )


async def stream_reply(request: ChatRequest) -> AsyncIterator[str]:
    if mock_mode_enabled():
        for token in re.findall(r"\S+\s*|\s+", mock_reply(request)):
            yield token
            await asyncio.sleep(0.025)
        return

    from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

    messages = [SystemMessage(content=build_system_prompt(request))]
    messages.extend(
        (HumanMessage if message.role == "user" else AIMessage)(content=message.content)
        for message in request.messages
    )
    async for chunk in init_chat_model(request.temperature).astream(messages):
        if isinstance(chunk.content, str) and chunk.content:
            yield chunk.content
