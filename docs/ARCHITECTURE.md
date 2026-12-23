# OMNEX Architecture

OMNEX currently has two separate execution paths: a browser-local chat prototype and an optional server-side agent API.

## Browser assistant request flow

1. The user opens the static web application over HTTPS or localhost.
2. The browser checks for WebGPU support and requests a GPU adapter.
3. The application loads WebLLM as an ES module.
4. WebLLM downloads/initializes the configured quantized Qwen model.
5. User messages and the system instruction are passed to the local model runtime.
6. Generated tokens are streamed into the chat interface.
7. The conversation is saved in browser local storage.

## Optional agent API flow

1. A client sends a conversation to the FastAPI endpoint `POST /api/agent/chat`.
2. FastAPI forwards the conversation and the allow-listed tool definitions to the configured Ollama service.
3. The model may request one of the permitted tools.
4. The server validates the requested tool name and arguments and executes only the corresponding read-only function.
5. Tool results are returned to the model for a final response, subject to a maximum tool-call step limit.
6. The API returns the answer and a record of tool events.

## Main components

| Component | Responsibility |
| --- | --- |
| HTML/CSS/JavaScript | Browser chat interface |
| WebGPU | Browser access to compatible GPU compute |
| WebLLM | Browser model loading and inference |
| Qwen2.5 0.5B | Current browser model |
| FastAPI | Optional server-side agent API |
| Ollama | Local model runtime for the agent API |
| `tools.py` | Allow-listed arithmetic, server status, and UTC-time tools |
| localStorage | Browser conversation history |
| Docker Compose | Optional self-hosted Ollama and API services |

## Network and privacy boundaries

The browser application needs network access to import WebLLM and retrieve model assets on first use. Its intended inference path is in-browser.

The optional agent API forwards prompts to the Ollama endpoint configured by the operator. The Compose configuration keeps Ollama on the private Docker network and binds the API to host loopback by default. The API currently has no authentication. Do not expose it publicly without an HTTPS reverse proxy, authentication, rate limiting, and monitoring.

## Agent capabilities and limits

The optional API can request only three read-only tools:

- basic arithmetic using a restricted Python AST evaluator;
- server resource status;
- current UTC time.

It cannot run shell commands, modify files, access arbitrary websites, manage processes, or perform external actions. The browser chat is not yet connected to the agent API.

## Design principles

- Local-first inference where supported.
- Clear disclosure of device and server requirements.
- Strict allow-listing for tools.
- No arbitrary code execution through model-generated tool calls.
- No fabricated claims about testing or capability.
- Small, understandable changes that are easy to review.
