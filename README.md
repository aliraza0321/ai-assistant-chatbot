# Tone Studio

**Live app:** [Open Tone Studio](https://ai-assistant-chatbot-omega.vercel.app)  
**Live API:** [Health endpoint](https://ai-assistant-chatbot-api.vercel.app/api/health)

A tone-adaptive chat workspace with React with JavaScript and JSX, Vite, Tailwind CSS and FastAPI. Groq generates streamed responses in seven styles. Set an Groq API key in the backend environment to use live responses. Mock mode remains available for local testing.

## Run locally

From the repository root, start the backend in one terminal.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m uvicorn app.main:app --reload --port 8000
```

Start the frontend in another terminal.

```powershell
cd frontend
npm install
npm run dev
```

Open the URL printed by Vite. Its development proxy forwards /api to port 8000. The backend reads environment variables from the process environment. Set GROQ_API_KEY for live responses, or set MOCK_MODE=true for local mock testing.

## Verify

From backend, run `.\.venv\Scripts\python -m pytest`. From frontend, run `npm run build`.

## Deployment

The frontend and FastAPI backend are deployed as separate Vercel projects.

- [Frontend](https://ai-assistant-chatbot-omega.vercel.app) uses the `frontend` root directory.
- [Backend](https://ai-assistant-chatbot-api.vercel.app/api/health) uses the `backend` root directory.

Set `BACKEND_URL` in the frontend project to the backend's base URL. The included serverless function forwards `/api` requests and streams responses. Live mode is enabled by default. Configure GROQ_API_KEY in the backend project before deploying.

The included `render.yaml` also describes an optional Render backend deployment.

## Groq configuration

Set `GROQ_API_KEY` in the backend environment. Optionally set `GROQ_MODEL` to an Groq LangChain model identifier such as `openai/gpt-oss-120b`. All presets use the same model. Each selection describes how the assistant should respond to you. Sad / Upset requests a calm, supportive response, while the other presets adjust formality, humor, precision, or simplicity. API usage is subject to Groq's limits and pricing.

For local tests without API usage, set `MOCK_MODE=true`. Never commit API keys to the repository.

## API

- GET /api/health returns service status.
- GET /api/config reports the current response mode.
- GET /api/tones lists tone instructions.
- POST /api/chat accepts messages, tone, custom_instruction, temperature and length. It returns SSE data frames containing text and a final [DONE] marker.
