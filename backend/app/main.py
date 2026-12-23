"""Optional OMNEX agent API backed by a local Ollama instance."""
from __future__ import annotations

import json
import os
from typing import Literal

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .tools import OLLAMA_TOOLS, run_tool

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:7b")
MAX_AGENT_STEPS = int(os.getenv("MAX_AGENT_STEPS", "4"))

app = FastAPI(
    title="OMNEX Agent API",
    version="0.1.0",
    description=(
        "Optional local-model agent API for OMNEX. It exposes only a small "
        "allow-list of read-only tools; it cannot run shell commands or modify files."
    ),
)


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=8000)


class AgentRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=20)


class AgentResponse(BaseModel):
    answer: str
    model: str
    tool_events: list[dict]


SYSTEM_PROMPT = (
    "You are OMNEX, a helpful assistant. Respond in the user's language. "
    "You may use the provided read-only tools when useful. Never claim a tool "
    "ran unless its result is present. You cannot execute shell commands, "
    "modify files, access arbitrary websites, or perform external actions. "
    "If asked to do something outside the available tools, explain the limit."
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "omnex-agent", "model": OLLAMA_MODEL}


@app.post("/api/agent/chat", response_model=AgentResponse)
async def agent_chat(request: AgentRequest) -> AgentResponse:
    messages: list[dict] = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(message.model_dump() for message in request.messages)
    events: list[dict] = []

    try:
        async with httpx.AsyncClient(timeout=180.0) as client:
            for _ in range(MAX_AGENT_STEPS):
                response = await client.post(
                    f"{OLLAMA_URL.rstrip('/')}/api/chat",
                    json={
                        "model": OLLAMA_MODEL,
                        "messages": messages,
                        "tools": OLLAMA_TOOLS,
                        "stream": False,
                    },
                )
                response.raise_for_status()
                payload = response.json()
                assistant_message = payload.get("message") or {}
                messages.append(assistant_message)

                tool_calls = assistant_message.get("tool_calls") or []
                if not tool_calls:
                    answer = assistant_message.get("content", "").strip()
                    if not answer:
                        answer = "Modeli nuk ktheu përgjigje tekstuale. Provo përsëri."
                    return AgentResponse(
                        answer=answer,
                        model=OLLAMA_MODEL,
                        tool_events=events,
                    )

                for call in tool_calls:
                    function = call.get("function") or {}
                    name = function.get("name", "")
                    arguments = function.get("arguments") or {}
                    try:
                        result = run_tool(name, arguments)
                        event = {"tool": name, "status": "success", "result": result}
                    except Exception as exc:
                        event = {"tool": name or "unknown", "status": "error", "error": str(exc)}
                    events.append(event)
                    messages.append(
                        {
                            "role": "tool",
                            "content": json.dumps(event, ensure_ascii=False),
                        }
                    )

    except httpx.HTTPStatusError as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Ollama returned HTTP {exc.response.status_code}. Check that the model is installed.",
        ) from exc
    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=503,
            detail="Could not connect to Ollama. Check the agent service configuration.",
        ) from exc
    except (ValueError, TypeError) as exc:
        raise HTTPException(status_code=502, detail=f"Invalid model response: {exc}") from exc

    raise HTTPException(
        status_code=502,
        detail="The agent reached its maximum tool-call steps without a final answer.",
    )
