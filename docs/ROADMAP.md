# OMNEX Roadmap

This roadmap describes possible future work. An item is not complete until the implementation exists, is reviewed, and has been tested.

## Near term

- [ ] Add a clear model download size/progress and recovery guidance.
- [ ] Add a user-facing diagnostic panel for WebGPU availability and browser errors.
- [ ] Add export/import for chat history controlled by the user.
- [ ] Add keyboard accessibility checks and screen-reader labels.
- [ ] Test on a documented range of Android and desktop browsers.
- [ ] Add automated static checks for HTML and JavaScript.

## Agent foundation (planned, not implemented)

- [ ] Define a permission model for tools and external actions.
- [ ] Add a read-only planning mode before any action is executed.
- [ ] Require explicit confirmation for file changes, network requests, or other consequential actions.
- [ ] Add a small, auditable tool registry with strict input validation.
- [ ] Log tool actions locally in a transparent activity panel.
- [ ] Add tests for denied permissions, malformed inputs, and interrupted actions.

## Longer term

- [ ] Evaluate optional larger models for devices with sufficient memory.
- [ ] Improve model selection and graceful fallback for devices without WebGPU.
- [ ] Publish reproducible performance measurements from real devices.
- [ ] Document dependency and model update procedures.

## Project status

The current release is an early-stage local chat prototype. No autonomous agent, remote hosting service, uptime guarantee, or production security certification is claimed.
