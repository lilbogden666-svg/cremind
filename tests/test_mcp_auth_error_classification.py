"""Regression tests for safe MCP OAuth error classification."""

from app.tools.mcp.mcp_agent_adapter import _is_auth_error


class UnauthorizedResponseError(Exception):
    status_code = 401


def test_auth_error_detects_http_401_without_logging_exception_text():
    secret_url = "https://example.invalid/mcp?token=do-not-log"
    assert _is_auth_error(UnauthorizedResponseError(secret_url))


def test_auth_error_detects_wrapped_mcp_auth_messages():
    assert _is_auth_error(RuntimeError("401 Unauthorized"))
    assert _is_auth_error(RuntimeError("Authentication required"))


def test_auth_error_rejects_non_auth_failures():
    assert not _is_auth_error(RuntimeError("invalid tool arguments"))
    assert not _is_auth_error(TimeoutError("request timed out"))
