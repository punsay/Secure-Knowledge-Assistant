"""Exercise the same local MCP transport used by Claude Desktop."""

import shutil
import tempfile
import unittest
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class ClaudeConnectionTests(unittest.IsolatedAsyncioTestCase):
    async def test_tools_and_connection_permissions(self):
        repository = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as directory:
            checkout = Path(directory)
            launcher = checkout / "start-mcp.sh"
            shutil.copyfile(repository / launcher.name, launcher)
            for name in (".venv", "sample_docs"):
                (checkout / name).symlink_to(repository / name, target_is_directory=True)
            (checkout / ".env").write_text("SKA_API_KEY=hr_key\n")
            for key in ("hr_key", "general_key", "invalid", "", None):
                environment = {"AUDIT_LOG_PATH": str(checkout / "audit.jsonl")}
                if key is not None:
                    environment["SKA_API_KEY"] = key
                connection = StdioServerParameters(
                    command="/bin/sh", args=[str(launcher)],
                    env=environment,
                )
                async with stdio_client(connection) as streams, ClientSession(*streams) as client:
                    await client.initialize()
                    tools = await client.list_tools()
                    self.assertEqual({t.name: set(t.inputSchema["properties"]) for t in tools.tools}, {
                        "list_sources": set(), "search_knowledge": {"question"},
                        "get_document_section": {"doc_id", "section_id"},
                    })
                    sources = await client.call_tool("list_sources", {})
                    section = await client.call_tool("get_document_section", {
                        "doc_id": "hr-leave-policy", "section_id": "annual-leave",
                    })
                    search = await client.call_tool("search_knowledge", {"question": ""})
                    if key == "hr_key":
                        self.assertIn("hr-leave-policy", str(sources.content))
                        self.assertEqual(section.structuredContent["citation"], "Leave Policy v2.0 → Annual Leave")
                        self.assertIn("24 days", str(section.content))
                        self.assertIn("not found", str(search.content))
                    elif key == "general_key":
                        self.assertFalse(sources.isError)
                        self.assertEqual(len(sources.content), 5)
                        self.assertNotIn("hr-leave-policy", str(sources.content))
                        missing = await client.call_tool("get_document_section", {
                            "doc_id": "missing", "section_id": "missing",
                        })
                        self.assertTrue(section.isError)
                        self.assertEqual(section.content, missing.content)
                        self.assertIn("not found", str(search.content))
                    else:
                        for result in (sources, section, search):
                            self.assertTrue(result.isError)
                            self.assertIn("Invalid API key", str(result.content))
