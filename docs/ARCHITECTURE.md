# OMNEX Architecture

## Current request flow

1. The user opens the static web application over HTTPS or localhost.
2. The browser checks for WebGPU support and requests a GPU adapter.
3. The application loads WebLLM as an ES module.
4. WebLLM downloads/initializes the configured quantized Qwen model.
5. User messages and the system instruction are passed to the local model runtime.
6. Generated tokens are streamed into the chat interface.
7. The conversation is saved in browser local storage.

## Main components

| Component | Responsibility |
| --- | --- |
| HTML structure | Chat layout, composer, controls, and message list |
| CSS | Responsive visual presentation |
| WebGPU | Browser access to compatible GPU compute |
| WebLLM | Model loading and inference runtime |
| Qwen2.5 0.5B | Local language model used by the current page |
| localStorage | Local conversation history |

## Network and privacy boundaries

The current application needs network access to import WebLLM and retrieve model assets on first use. The intended inference path is in-browser. The project does not currently include a backend API, account system, remote database, or server-side conversation storage.

Users should inspect browser network requests and avoid entering sensitive information until they have independently reviewed the exact deployed version and its dependencies.

## Agent capabilities: current status

OMNEX currently provides conversational text generation. It does **not** yet execute tools, run shell commands, browse the web autonomously, access user files, or perform external actions. These capabilities would require separate, permissioned modules and explicit user confirmation before any consequential action.

## Design principles

- Local-first inference where supported.
- Clear disclosure of device and browser requirements.
- No fabricated claims about model capability or testing.
- Small, understandable changes that are easy to review.
- Explicit user consent for any future tool execution.
