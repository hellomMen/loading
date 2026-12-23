"""Small, read-only tools available to the OMNEX agent.

No shell, filesystem, arbitrary network, or process-control tools are exposed.
"""
from __future__ import annotations

import ast
import datetime as dt
import operator
import platform
from typing import Any

import psutil


_ALLOWED_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
_ALLOWED_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def _eval_node(node: ast.AST) -> float | int:
    if isinstance(node, ast.Expression):
        return _eval_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        if abs(node.value) > 1_000_000_000:
            raise ValueError("Number is outside the allowed range.")
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINARY:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 8:
            raise ValueError("Exponent is too large.")
        result = _ALLOWED_BINARY[type(node.op)](left, right)
        if abs(result) > 1_000_000_000:
            raise ValueError("Result is outside the allowed range.")
        return result
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY:
        return _ALLOWED_UNARY[type(node.op)](_eval_node(node.operand))
    raise ValueError("Only basic arithmetic is allowed.")


def calculate(expression: str) -> dict[str, Any]:
    """Evaluate basic arithmetic without eval(), exec(), or external access."""
    if not expression or len(expression) > 120:
        raise ValueError("Expression must contain 1–120 characters.")
    tree = ast.parse(expression, mode="eval")
    result = _eval_node(tree)
    return {"expression": expression, "result": result}


def get_server_status() -> dict[str, Any]:
    """Return read-only system resource information."""
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")
    return {
        "platform": platform.platform(),
        "python": platform.python_version(),
        "cpu_count": psutil.cpu_count(logical=True),
        "cpu_percent": psutil.cpu_percent(interval=0.1),
        "memory_total_gb": round(memory.total / (1024**3), 2),
        "memory_available_gb": round(memory.available / (1024**3), 2),
        "memory_percent": memory.percent,
        "disk_total_gb": round(disk.total / (1024**3), 2),
        "disk_free_gb": round(disk.free / (1024**3), 2),
        "disk_percent": disk.percent,
    }


def get_utc_time() -> dict[str, str]:
    """Return the current UTC time."""
    return {"utc": dt.datetime.now(dt.timezone.utc).isoformat()}


TOOL_FUNCTIONS = {
    "calculate": calculate,
    "get_server_status": get_server_status,
    "get_utc_time": get_utc_time,
}

OLLAMA_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Calculate a basic arithmetic expression. Only numbers and + - * / // % ** parentheses are supported.",
            "parameters": {
                "type": "object",
                "properties": {"expression": {"type": "string"}},
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_server_status",
            "description": "Read CPU, memory, disk, operating system, and Python runtime statistics for this OMNEX server.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_utc_time",
            "description": "Get the current UTC date and time.",
            "parameters": {"type": "object", "properties": {}},
        },
    },
]


def run_tool(name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """Run one allow-listed, read-only tool."""
    function = TOOL_FUNCTIONS.get(name)
    if function is None:
        raise ValueError(f"Tool is not permitted: {name}")
    if name == "calculate":
        return function(str(arguments.get("expression", "")))
    if arguments:
        raise ValueError(f"{name} does not accept arguments.")
    return function()
