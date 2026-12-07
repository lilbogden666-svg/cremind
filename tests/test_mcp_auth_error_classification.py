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



def test_mcp_oauth_storage_key_does_not_expose_credential_path():
    from app.tools.mcp.mcp_auth import MCPOAuthClient

    secret_url = "https://hanami.su/mcp/k/super-secret-key"
    storage_key = MCPOAuthClient._url_to_storage_key(secret_url)

    assert "super-secret-key" not in storage_key
    assert MCPOAuthClient._url_to_storage_key(
        "https://hanami.su/mcp/k/another-secret"
    ) != storage_key
    query_url = "https://hanami.su/mcp?api_key=query-secret"
    query_key = MCPOAuthClient._url_to_storage_key(query_url)
    assert "query-secret" not in query_key
    assert query_key != MCPOAuthClient._url_to_storage_key(
        "https://hanami.su/mcp?api_key=other-secret"
    )


def test_mcp_oauth_storage_key_migrates_legacy_credentials():
    from app.tools.mcp.mcp_auth import MCPOAuthClient, ACCESS_TOKEN

    class FakeStorage:
        def __init__(self):
            self.values = {("legacy-secret-path", "default", ACCESS_TOKEN): "existing-token"}
            self.saved = []
            self.deleted = []

        def get_token(self, agent_name, profile, agent_type="mcp", token_kind=ACCESS_TOKEN):
            return self.values.get((agent_name, profile, token_kind), "")

        def save_token(self, agent_name, profile, token, agent_type="mcp", token_kind=ACCESS_TOKEN):
            self.saved.append((agent_name, profile, token, token_kind))
            self.values[(agent_name, profile, token_kind)] = token

        def delete_token(self, agent_name, profile, agent_type="mcp", token_kind=ACCESS_TOKEN):
            self.deleted.append((agent_name, profile, token_kind))
            self.values.pop((agent_name, profile, token_kind), None)
            return True

    client = MCPOAuthClient.__new__(MCPOAuthClient)
    client.storage = FakeStorage()
    client._storage_key = "opaque-new-key"
    client._legacy_storage_key = "legacy-secret-path"

    assert client._get_stored_token("default", ACCESS_TOKEN) == "existing-token"
    assert client.storage.values[("opaque-new-key", "default", ACCESS_TOKEN)] == "existing-token"
    assert ("legacy-secret-path", "default", ACCESS_TOKEN) in client.storage.deleted



def test_unlink_migrates_and_removes_legacy_access_and_refresh_tokens():
    from app.tools.mcp.mcp_auth import MCPOAuthClient, ACCESS_TOKEN, REFRESH_TOKEN

    class FakeStorage:
        def __init__(self):
            self.values = {
                ("legacy-secret-path", "default", ACCESS_TOKEN): "access",
                ("legacy-secret-path", "default", REFRESH_TOKEN): "refresh",
            }

        def get_token(self, agent_name, profile, agent_type="mcp", token_kind=ACCESS_TOKEN):
            return self.values.get((agent_name, profile, token_kind), "")

        def save_token(self, agent_name, profile, token, agent_type="mcp", token_kind=ACCESS_TOKEN):
            self.values[(agent_name, profile, token_kind)] = token

        def delete_token(self, agent_name, profile, agent_type="mcp", token_kind=ACCESS_TOKEN):
            return self.values.pop((agent_name, profile, token_kind), None) is not None

    client = MCPOAuthClient.__new__(MCPOAuthClient)
    client.storage = FakeStorage()
    client._storage_key = "opaque-new-key"
    client._legacy_storage_key = "legacy-secret-path"
    client.profile = "default"
    client.token = "access"

    assert client.unlink_token()
    assert not any(key[0] == "legacy-secret-path" for key in client.storage.values)
    assert not any(key[0] == "opaque-new-key" for key in client.storage.values)
    assert client.token is None



def test_mcp_stub_card_and_user_error_do_not_expose_endpoint_secrets():
    from app.tools.mcp.tool import build_mcp_stub

    secret_url = "https://example.invalid/mcp/k/super-secret?token=hidden"
    stub = build_mcp_stub(
        url=secret_url,
        name="Example MCP",
        owner_profile=None,
        error=secret_url,
        description=secret_url,
    )
    card = stub._adapter.create_synthetic_card()

    assert "super-secret" not in str(card.url)
    assert "token=hidden" not in str(card.url)
    assert "super-secret" not in card.description
    assert "token=hidden" not in card.description
    assert "super-secret" not in (stub.connection_error or "")
