import asyncio
import os
import re
from collections.abc import AsyncIterator
from .mock_responder import mock_reply
from .schemas import ChatRequest
from .tones import build_system_prompt


def init_chat_model(temperature: float = 0.7):
    from langchain.chat_models import init_chat_model as initialize

    return initialize(
        os.environ.get("CHAT_MODEL", "openai:gpt-4o-mini"), temperature=temperature
    )


async def stream_reply(request: ChatRequest) -> AsyncIterator[str]:
    if os.getenv("MOCK_MODE", "true").lower() == "true":
        for token in re.findall(r"\S+\s*|\s+", mock_reply(request)):
            yield token
            await asyncio.sleep(0.025)
        return
    from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

    messages = [SystemMessage(content=build_system_prompt(request))]
    messages.extend(
        (HumanMessage if m.role == "user" else AIMessage)(content=m.content)
        for m in request.messages
    )
    async for chunk in init_chat_model(request.temperature).astream(messages):
        if isinstance(chunk.content, str):
            yield chunk.content
