from .schemas import ChatRequest

TONES = {
    "professional": "Use clear, polished and professional language.",
    "casual": "Be warm, conversational and friendly.",
    "sarcastic": "Use light, witty sarcasm while remaining helpful.",
    "technical": "Be concise, precise and technical.",
    "eli5": "Explain simply using everyday analogies.",
    "sad": "Use a subdued, gently emotional tone that conveys sadness or disappointment. Remain respectful and helpful.",
    "custom": "Follow the user's requested style.",
}


def build_system_prompt(request: ChatRequest) -> str:
    style = TONES[request.tone]
    if request.tone == "custom" and request.custom_instruction:
        style += " " + request.custom_instruction
    return f"You are a helpful assistant. {style} Keep the response {request.length}."
