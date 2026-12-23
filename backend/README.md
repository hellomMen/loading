# OMNEX Agent API (experimental)

This optional backend adds a small agent loop backed by a locally hosted Ollama model. It is separate from the browser-only chat in `index.html`; the web UI does not call this API yet.

## Included tools

The agent can request only these read-only tools:

- `calculate` — bounded basic arithmetic evaluated through a restricted Python AST.
- `get_server_status` — CPU, memory, disk, OS, and Python runtime information.
- `get_utc_time` — current UTC timestamp.

There is deliberately no shell execution, arbitrary file access, arbitrary network browsing, process control, or write operation.

## Run with Docker Compose

From the repository root:

```bash
docker compose up -d --build
docker exec -it omnex-ollama ollama pull qwen2.5:7b
```

Check health:

```bash
curl http://127.0.0.1:8000/health
```

Open the interactive API documentation at `http://127.0.0.1:8000/docs`.

Send a message:

```bash
curl -X POST http://127.0.0.1:8000/api/agent/chat \
  -H 'Content-Type: application/json' \
  -d '{"messages":[{"role":"user","content":"Sa RAM ka ky serveri dhe sa është 18 * 24?"}]}'
```

The default model is `qwen2.5:7b`. Model availability and memory requirements depend on the Ollama model variant. A server with 16 GB RAM is a more practical target than a small 1–2 GB VPS, but actual performance still depends on CPU, memory allocation, and quantization.

## Run without Docker

Install Ollama separately and make sure it is reachable. Then:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
OLLAMA_URL=http://127.0.0.1:11434 uvicorn backend.app.main:app --host 127.0.0.1 --port 8000
```

For this command, run it from the repository root. The Docker image uses `backend/app` as its working package.

## Security notes

- The Compose configuration binds the API to `127.0.0.1`, not all public interfaces.
- Ollama's port is not published to the host.
- Put a properly configured HTTPS reverse proxy and authentication in front of the API before remote access.
- Do not expose the API publicly without authentication, rate limits, and monitoring.
- The API is experimental and has not yet been independently security audited.
- The agent loop has a configurable maximum number of tool-call rounds.
