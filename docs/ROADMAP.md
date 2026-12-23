# OMNEX Roadmap

This roadmap describes planned work. An item is not complete until the implementation exists, is reviewed, and has been tested.

## Near term

- [ ] Connect the optional agent API to the browser UI with an explicit local/server mode selector.
- [ ] Add authentication and rate limiting before any remote deployment.
- [ ] Add a clear model download size/progress and recovery guide.
- [ ] Add a user-facing diagnostic panel for WebGPU availability and browser errors.
- [ ] Add export/import for chat history controlled by the user.
- [ ] Add keyboard accessibility checks and screen-reader labels.
- [ ] Test on a documented range of Android and desktop browsers.
- [ ] Expand automated tests to cover the API and Ollama tool-call loop.

## Agent foundation

- [x] Add a small, allow-listed tool registry.
- [x] Restrict initial tools to read-only arithmetic, server status, and UTC time.
- [x] Bound the number of tool-call rounds.
- [ ] Add explicit per-request user consent for future tools with side effects.
- [ ] Add local audit history for tool calls.
- [ ] Add tests for malformed model tool calls and interrupted requests.

## Longer term

- [ ] Evaluate optional larger models for servers with sufficient memory.
- [ ] Improve model selection and graceful fallback for devices without WebGPU.
- [ ] Publish reproducible performance measurements from real devices.
- [ ] Document dependency and model update procedures.
- [ ] Complete an independent security review before production use.

## Project status

OMNEX is experimental software. The browser chat and optional agent API are separate components. The project does not claim production readiness, a hosted uptime guarantee, or security certification.
