import unittest

from app.tools.mcp.mcp_connection import redact_mcp_url, safe_mcp_url


class MCPUrlRedactionTests(unittest.TestCase):
    def test_safe_url_keeps_only_origin(self):
        url = "https://hanami.su/mcp/k/super-secret-key?token=query-secret"
        self.assertEqual(safe_mcp_url(url), "https://hanami.su")

    def test_redact_removes_embedded_path_and_query_secrets(self):
        url = "https://hanami.su/mcp/k/super-secret-key?token=query-secret"
        message = f"request to {url} failed"
        redacted = redact_mcp_url(message, url)
        self.assertIn("https://hanami.su", redacted)
        self.assertNotIn("super-secret-key", redacted)
        self.assertNotIn("query-secret", redacted)

    def test_redact_removes_secret_when_error_contains_only_path_segment(self):
        url = "https://hanami.su/mcp/k/super-secret-key"
        redacted = redact_mcp_url(
            "TLS handshake failed for super-secret-key",
            url,
        )
        self.assertNotIn("super-secret-key", redacted)
        self.assertIn("[redacted]", redacted)

    def test_safe_url_supports_ipv6_and_port(self):
        self.assertEqual(
            safe_mcp_url("https://[2001:db8::1]:8443/mcp/secret"),
            "https://[2001:db8::1]:8443",
        )


if __name__ == "__main__":
    unittest.main()
