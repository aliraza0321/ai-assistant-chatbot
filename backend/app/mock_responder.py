import re

from .schemas import ChatRequest


def mock_reply(request: ChatRequest) -> str:
    question = next(
        (m.content for m in reversed(request.messages) if m.role == "user"),
        "your question",
    )
    tone = request.tone
    if tone == "custom":
        instruction = request.custom_instruction.lower()
        if any(
            word in instruction for word in ("simple", "child", "beginner", "analogy")
        ):
            tone = "eli5"
        elif any(
            word in instruction for word in ("funny", "witty", "sarcastic", "humor")
        ):
            tone = "sarcastic"
        elif any(word in instruction for word in ("technical", "precise", "formal")):
            tone = "technical"
        elif any(word in instruction for word in ("friendly", "casual", "warm")):
            tone = "casual"
        else:
            tone = "professional"
    if re.search(r"\bapis?\b", question, re.I):
        body = {
            "professional": "An API (Application Programming Interface) is a defined way for software systems to communicate. It specifies the requests they can make and the responses they receive.",
            "casual": "An API is a friendly middleman between apps. You ask for something, and it brings back the data you need.",
            "sarcastic": "An API is how apps politely ask each other for things. Because apparently even software needs a waiter.",
            "technical": "An API defines a contract for interaction between software components. For example, an HTTP API exposes endpoints that accept requests and return structured responses.",
            "sad": "An API is a way for software systems to communicate. We can take it one step at a time: one app asks another for information, and the other sends a response.",
            "eli5": "An API is like a restaurant menu and waiter. You pick something from the menu, and the waiter brings it from the kitchen.",
        }[tone]
        detail = (
            " For example, a weather app can request a forecast from a weather service."
        )
        creative = " Think of a weather app asking a remote service what tomorrow's skies might look like."
    else:
        excerpt = question[:160].replace("\n", " ")
        lead = {
            "professional": "Here is a structured approach",
            "casual": "Let’s break it down",
            "sarcastic": "A wonderfully ambitious question",
            "technical": "A practical analysis starts here",
            "sad": "Let’s take this at a pace that feels manageable",
            "eli5": "Imagine we are learning this together",
        }[tone]
        body = f"{lead} for “{excerpt}”. The mock assistant demonstrates response styles and cannot research or reason about arbitrary topics."
        detail = (
            " If you're feeling upset, we can focus on one small next step. "
            "What would feel most helpful right now?"
            if tone == "sad"
            else " Start by defining the goal, identifying the key concepts, and checking an example."
        )
        creative = (
            " Try picturing a concrete example, then follow it one step at a time."
        )
    if request.length != "short":
        body += creative if request.temperature >= 1.2 else detail
    if request.length == "long":
        body += "\n\n**Try this**\n- Identify the main idea.\n- Work through a concrete example.\n- Review the result."
    return body
