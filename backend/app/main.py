import json
from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from .schemas import ChatRequest
from .tones import TONES
from .llm import stream_reply

app = FastAPI(title="Tone Studio API")


@app.get("/api/health")
async def health():
    return {"status": "ok"}


@app.get("/api/tones")
async def tones():
    return TONES


@app.post("/api/chat")
async def chat(request: ChatRequest):
    async def events():
        async for token in stream_reply(request):
            yield "data: " + json.dumps({"text": token}) + "\n\n"
        yield "data: [DONE]\n\n"

    return StreamingResponse(
        events(), media_type="text/event-stream", headers={"Cache-Control": "no-cache"}
    )
