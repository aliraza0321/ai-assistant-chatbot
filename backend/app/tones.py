from .schemas import ChatRequest

TONES = {
    "professional": "The user prefers professional treatment. Respond respectfully, clearly, and with polished language.",
    "casual": "The user prefers a relaxed, friendly conversation. Respond warmly and naturally.",
    "sarcastic": "The user enjoys playful sarcasm. Use light, situational humor without mocking or insulting the user. Be sincere when the topic is sensitive.",
    "technical": "The user wants concise technical explanations. Prioritize precise terminology, concrete details, and direct answers.",
    "eli5": "The user wants easy-to-understand explanations. Use simple language, everyday analogies, and small steps without talking down to them.",
    "sad": "The user is feeling sad or upset. Respond with calm warmth and empathy. Acknowledge their feelings, offer manageable ways to help, and ask a gentle question when appropriate. Avoid mirroring sadness, minimizing their feelings, or forcing positivity.",
    "custom": "The user has specified how they prefer to be treated. Adapt your response to those preferences while remaining helpful and respectful.",
}


def build_system_prompt(request: ChatRequest) -> str:
    style = TONES[request.tone]
    if request.tone == "custom" and request.custom_instruction:
        style += " User preference: " + request.custom_instruction
    return (
        "You are a helpful assistant. Treat the selected setting as guidance about "
        "the user's needs and preferred interaction. Answer the user's actual "
        "question and adapt to their emotional context. "
        f"{style} Keep the response {request.length}."
    )
