# OMNEX — Local AI Assistant

OMNEX is an experimental, browser-based AI assistant focused on accessible Albanian-language conversations, including the Kosovo dialect. Its goal is to make a small language model usable directly on a user's device, without requiring an application API key or sending chat messages to a hosted inference API.

> **Project status:** early-stage community project. The current implementation is a local-model chat prototype, not a production-ready autonomous agent.

## Highlights

- **Local inference in the browser** using WebLLM and WebGPU.
- **Albanian-first instructions** with support for natural Kosovo Albanian phrasing.
- **No application API key** is required for the local model.
- **Conversation history** is stored in the browser's local storage.
- **Responsive interface** designed for mobile and desktop screens.
- **Progress feedback** while the model is being downloaded and initialized.

## Current implementation

The main application is a static web page:

- `index.html` — primary OMNEX application.
- `v2/index.html` — alternate/versioned interface.

The current page initializes `Qwen2.5-0.5B-Instruct-q4f32_1-MLC` through the `@mlc-ai/web-llm` package and runs inference with WebGPU when the browser and device support it.

### Important limitations

- A compatible browser with WebGPU support is required.
- The first launch downloads model files and can use substantial bandwidth and device storage.
- Performance depends on the user's GPU, memory, browser, and device temperature.
- The current implementation is a chat assistant. Tool execution, external actions, persistent cloud memory, and autonomous agent workflows are **not implemented**.
- Browser local storage is device/browser-specific and can be cleared by the user.
- OMNEX does not provide a hosted model endpoint or a 24/7 server.

## Run locally

1. Clone this repository:
   ```bash
   git clone https://github.com/hellomMen/loading.git
   cd loading
   ```
2. Serve the directory over localhost. For example, with Python:
   ```bash
   python3 -m http.server 8000
   ```
3. Open `http://localhost:8000` in a WebGPU-compatible browser.
4. Select **Aktivizo AI** and wait for the model initialization to complete.

For deployment, serve the static files over HTTPS. WebGPU and browser security requirements may prevent the app from working when opened directly as a local `file://` URL.

## Technology

- HTML, CSS, JavaScript (ES modules)
- [WebLLM](https://github.com/mlc-ai/web-llm)
- [Qwen2.5](https://huggingface.co/Qwen)
- WebGPU

Model weights and third-party packages are provided by their respective publishers and remain subject to their own licenses and terms. The MIT license in this repository applies to OMNEX project code, not to third-party model weights or dependencies.

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening an issue or pull request. Useful contributions include bug reports from real devices, accessibility improvements, documentation, performance measurements, and carefully scoped code changes.

Please do not submit fabricated benchmark results, fake usage claims, or commits that only exist to inflate activity.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md) for planned work. Roadmap items are proposals until implemented and tested.

## Privacy

The current local inference design is intended to keep prompt processing on the user's device after model files have been downloaded. The initial model download and external JavaScript package import require network access. Review the source code and browser network activity before using OMNEX with sensitive information. Do not assume that every future feature will remain local unless it is explicitly documented and verified.

## License

OMNEX project code is licensed under the [MIT License](LICENSE). Third-party components and model assets are not relicensed by this notice.
