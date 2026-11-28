"""Exercise the HTTP boundary with the same requests an MCP client sends."""

import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from starlette.testclient import TestClient

from secure_knowledge_assistant.api import create_app
from secure_knowledge_assistant.search import PolicySearch


class HTTPTests(unittest.TestCase):
    def setUp(self):
        directory = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.revoked = directory / "revoked"
        self.revoked.touch()
        self.audit = directory / "audit"
        self.enterContext(patch.dict(os.environ, SKA_REVOKED_KEYS_FILE=str(self.revoked),
                                     AUDIT_LOG_PATH=str(self.audit), SKA_API_KEY="hr_key"))
        self.client = self.enterContext(TestClient(create_app(), base_url="http://127.0.0.1:8000"))
        self.calls = [("/ask", {"question": "How much annual leave?"})]
        for tool, arguments in [
            ("search_knowledge", {"question": ""}),
            ("get_document_section", {"doc_id": "hr-leave-policy", "section_id": "annual-leave"}),
            ("list_sources", {}),
        ]:
            self.calls.append(("/mcp", {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                                       "params": {"name": tool, "arguments": arguments}}))

    def post(self, call, key):
        path, body = call
        headers = {"Accept": "application/json, text/event-stream"}
        if key is not None:
            headers["X-API-Key"] = key
        return self.client.post(path, json=body, headers=headers)

    def test_rejections_precede_every_operation(self):
        sources = self.post(self.calls[-1], "hr_key").json()["result"]
        self.assertIn("hr-leave-policy", str(sources))
        self.revoked.write_text("hr_key\n")
        workflow = self.enterContext(patch("secure_knowledge_assistant.api.run_workflow"))
        operations = [self.enterContext(patch.object(PolicySearch, name))
                      for name in ("search_knowledge", "get_document_section", "list_sources")]
        for key in (None, "unknown", "hr_key"):
            for call in self.calls:
                with self.subTest(key=key, call=call):
                    response = self.post(call, key)
                    self.assertEqual(response.status_code, 401)
                    self.assertEqual(response.json(), {"error": "Invalid API key"})
        for operation in [workflow, *operations]:
            operation.assert_not_called()
        events = [json.loads(line) for line in self.audit.read_text().splitlines()]
        self.assertEqual([e["outcome"] for e in events[-12:]], ["unauthorized"] * 12)
        self.assertNotIn("hr_key", self.audit.read_text())

    def test_valid_http_tools_use_the_request_identity(self):
        for call in self.calls[1:]:
            result = self.post(call, "general_key").json()["result"]
            if call[1]["params"]["name"] == "list_sources":
                self.assertFalse(result["isError"])
                self.assertNotIn("hr-leave-policy", str(result))
            else:
                self.assertTrue(result["isError"])
                self.assertIn("not found", str(result))
        section = self.post(self.calls[2], "hr_key").json()["result"]["structuredContent"]
        self.assertEqual(section["citation"], "Leave Policy v2.0 → Annual Leave")

    def test_ask_response_contract(self):
        answer = {"answer": "24 days", "citations": [{"title": "Leave Policy", "version": "2.0",
                  "heading": "Annual Leave", "section_id": "hr-leave-policy/annual%20leave"}]}
        with patch("secure_knowledge_assistant.api.run_workflow",
                   return_value={**answer, "retry_count": 0}) as workflow:
            response = self.post(self.calls[0], "hr_key")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json(), answer)
            workflow.assert_called_once_with("hr_key", "How much annual leave?")
        self.assertEqual(self.post(("/ask", {}), "hr_key").status_code, 400)
