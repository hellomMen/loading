import pytest

from app.tools import calculate, run_tool


def test_calculate_respects_operator_precedence():
    assert calculate("2 + 3 * 4")["result"] == 14


def test_calculate_supports_parentheses():
    assert calculate("(10 - 4) / 2")["result"] == 3


@pytest.mark.parametrize("expression", ["__import__('os')", "open('/etc/passwd')", "2 ** 99"])
def test_calculate_rejects_unsafe_or_excessive_expressions(expression):
    with pytest.raises((ValueError, TypeError)):
        calculate(expression)


def test_unknown_tool_is_rejected():
    with pytest.raises(ValueError):
        run_tool("run_shell", {"command": "whoami"})


def test_server_status_is_read_only_and_structured():
    result = run_tool("get_server_status", {})
    assert "memory_total_gb" in result
    assert "cpu_count" in result
