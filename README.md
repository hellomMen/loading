# OMNEX — Local AI Assistant & Agent

OMNEX is an experimental, Albanian-first AI project with two parts:

1. A browser-based local chat assistant that runs a compact language model through WebLLM and WebGPU.
2. An optional server-side agent API backed by a locally hosted Ollama model, with a deliberately small set of read-only tools.

The project focuses on accessible Albanian-language conversations, including Kosovo Albanian, and on making local AI understandable and self-hostable.

> **Project status:** early-stage experimental software. The browser chat and optional agent API are separate components. The agent API is not yet connected to the browser interface and has not been independently security audited.

## Features

### Browser assistant

- Local inference in the browser using WebLLM and WebGPU.
- Albanian-first system instructions, including Kosovo dialect phrasing.
- No application API key for the local browser model.
- Conversation history stored in browser local storage.
- Responsive interface for mobile and desktop.
- Model initialization progress and basic error handling.

### Optional agent API

- FastAPI service backed by a local Ollama model.
- Allow-listed read-only tools: arithmetic, server resource status, and UTC time.
- Bounded agent tool-call loop.
- No shell execution, arbitrary file access, arbitrary network browsing, or write tools.
- Docker Compose setup for self-hosting.

## Repository structure

- `index.html` — primary browser assistant.
- `v2/index.html` — alternate/versioned interface.
- `backend/app/main.py` — optional agent API.
- `backend/app/tools.py` — safe, read-only tool implementations.
- `backend/tests/` — unit tests for tool restrictions.
- `docker-compose.yml` — local Ollama and agent services.
- `docs/` — architecture and roadmap.

## Browser assistant: run locally

1. Clone the repository:
   ```bash
   git clone https://github.com/hellomMen/loading.git
   cd loading
   ```
2. Serve the directory:
   ```bash
   python3 -m http.server 8000
   ```
3. Open `http://localhost:8000` in a WebGPU-compatible browser.
4. Select **Aktivizo AI** and wait for the model initialization.

For deployment, serve the static files over HTTPS. WebGPU and browser security requirements may prevent the app from working from a `file://` URL.

The current browser page initializes `Qwen2.5-0.5B-Instruct-q4f32_1-MLC` through `@mlc-ai/web-llm`. The first launch downloads model files and can use substantial bandwidth and device storage.

## Optional agent API

The agent service uses a separate Ollama model and is not currently wired into the browser UI.

From the repository root:

```bash
docker compose up -d --build
docker exec -it omnex-ollama ollama pull qwen2.5:7b
curl http://127.0.0.1:8000/health
```

API documentation is available at `http://127.0.0.1:8000/docs` on the host. The API is bound to localhost by default. Read [backend/README.md](backend/README.md) before exposing it on a network.

A 7B model can require substantial memory; a 16 GB RAM server is a more practical target than a 1–2 GB VPS, but actual performance depends on model quantization and CPU resources.

## Technology

- HTML, CSS, JavaScript modules
- [WebLLM](https://github.com/mlc-ai/web-llm) and WebGPU
- [Qwen2.5](https://huggingface.co/Qwen)
- Python, FastAPI, Pydantic, HTTPX, psutil
- [Ollama](https://ollama.com/)

Third-party packages and model assets retain their own licenses and terms. The MIT license in this repository applies to OMNEX project code, not to third-party model weights or dependencies.

## Privacy and security

The browser assistant's intended inference path is local after model assets are downloaded, but initial downloads and JavaScript package imports require network access. The optional agent API sends prompts to the Ollama service configured by the operator. Review the source code and network configuration before using sensitive information.

The agent API exposes only a small read-only tool allow-list. It is experimental, has no built-in user authentication, and must not be exposed publicly without an HTTPS reverse proxy, authentication, rate limiting, and monitoring. It is not intended for safety-critical use.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. Useful contributions include real-device testing, Albanian language improvements, accessibility, performance, documentation, and security reviews.

Please do not submit fabricated benchmarks, fake usage claims, or commits that only exist to inflate activity.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md). Roadmap items are proposals until implemented and tested.

## License

OMNEX project code is licensed under the [MIT License](LICENSE). Third-party components and model assets are not relicensed by this notice.
