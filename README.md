# Tone Studio

**Live app:** [Open Tone Studio](https://ai-assistant-chatbot-omega.vercel.app)  
**Live API:** [Health endpoint](https://ai-assistant-chatbot-api.vercel.app/api/health)

A tone-adaptive chat workspace with React with JavaScript and JSX, Vite, Tailwind CSS and FastAPI. The default mock engine runs locally without an API key. It demonstrates seven styles, response length, and streamed output. Mock responses are deterministic demonstrations and cannot answer arbitrary questions.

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

Open the URL printed by Vite. Its development proxy forwards /api to port 8000. No key or environment file is needed. The backend reads environment variables from the process environment.

## Verify

From backend, run `.\.venv\Scripts\python -m pytest`. From frontend, run `npm run build`.

## Deployment

The frontend and FastAPI backend are deployed as separate Vercel projects.

- [Frontend](https://ai-assistant-chatbot-omega.vercel.app) uses the `frontend` root directory.
- [Backend](https://ai-assistant-chatbot-api.vercel.app/api/health) uses the `backend` root directory.

Set `BACKEND_URL` in the frontend project to the backend's base URL. The included serverless function forwards `/api` requests and streams responses. Mock mode is enabled by default and needs no API key.

The included `render.yaml` also describes an optional Render backend deployment.

## Optional live model

Set MOCK_MODE=false and CHAT_MODEL to a LangChain model identifier such as openai:gpt-4o-mini in the backend process environment. Configure the corresponding provider credentials separately. The default installation includes the OpenAI integration. Other providers require their respective LangChain packages.

## API

- GET /api/health returns service status.
- GET /api/tones lists tone instructions.
- POST /api/chat accepts messages, tone, custom_instruction, temperature and length. It returns SSE data frames containing text and a final [DONE] marker.
