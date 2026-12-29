import json
import logging
import os

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse

from .llm import mock_mode_enabled, stream_reply
from .model_errors import model_error_message
from .schemas import ChatRequest
from .tones import TONES

app = FastAPI(title="Tone Studio API")


@app.get("/api/health")
async def health():
    return {"status": "ok"}


@app.get("/api/config")
async def config():
    return {"mode": "mock" if mock_mode_enabled() else "live"}


@app.get("/api/tones")
async def tones():
    return TONES


@app.post("/api/chat")
async def chat(request: ChatRequest):
    if not mock_mode_enabled() and not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=503, detail="OpenAI is not configured.")

    async def events():
        try:
            async for token in stream_reply(request):
                yield "data: " + json.dumps({"text": token}) + "\n\n"
        except Exception as error:
            logging.warning("Model request failed (%s)", type(error).__name__)
            yield "data: " + json.dumps({"error": model_error_message(error)}) + "\n\n"
            return
        yield "data: [DONE]\n\n"

    return StreamingResponse(
        events(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"}
    )
