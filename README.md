# Tone Studio

A tone-adaptive chat workspace with React, Vite, Tailwind CSS and FastAPI. The default mock engine runs locally without an API key. It demonstrates seven styles, response length, and streamed output. Mock responses are deterministic demonstrations and cannot answer arbitrary questions.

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

The included render.yaml describes a mock-mode Render service. The frontend can be built with `npm run build` and served from dist. For Vercel, set the project root to frontend and configure BACKEND_URL to the deployed Render service URL. The included serverless function forwards /api requests and streams responses. This requires a deployed backend URL. Alternatively set VITE_API_URL to the backend base URL at build time when your hosting setup supports cross-origin requests. The Vercel configuration supplies build settings only.

## Optional live model

Set MOCK_MODE=false and CHAT_MODEL to a LangChain model identifier such as openai:gpt-4o-mini in the backend process environment. Configure the corresponding provider credentials separately. The default installation includes the OpenAI integration. Other providers require their respective LangChain packages.

## API

- GET /api/health returns service status.
- GET /api/tones lists tone instructions.
- POST /api/chat accepts messages, tone, custom_instruction, temperature and length. It returns SSE data frames containing text and a final [DONE] marker.
