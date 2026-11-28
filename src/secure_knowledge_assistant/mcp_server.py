"""Local Claude Desktop tools for Secure Knowledge Assistant."""

import os
from dataclasses import dataclass

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError

from .audit import SectionNotFound
from .parser import PolicySection
from .search import PolicySearch, PolicySource


@dataclass(frozen=True)
class CitedSection(PolicySection):
    citation: str


def cited_section(section: PolicySection) -> CitedSection:
    label = f"{section.title} v{section.version} → {section.heading}"
    return CitedSection(**vars(section), citation=label)


def create_server(*, http: bool = False) -> FastMCP:
    server = FastMCP("Secure Knowledge Assistant", stateless_http=http, json_response=http)
    policies = PolicySearch()

    def call(operation, *args):
        # Claude supplies only business arguments. The local connection supplies the key.
        try:
            if http:
                request = server.get_context().request_context.request
                key = request.headers.get("x-api-key", "")
            else:
                key = os.environ.get("SKA_API_KEY", "")
            return operation(key, *args)
        except (PermissionError, SectionNotFound) as error:
            raise ToolError(str(error)) from None
        except Exception:
            raise ToolError("Policy service unavailable") from None

    @server.tool()
    def list_sources() -> list[PolicySource]:
        """List the current policy documents available to this caller."""
        return call(policies.list_sources)

    @server.tool()
    def get_document_section(doc_id: str, section_id: str) -> CitedSection:
        """Read a policy section. For the visible source, show only its citation field."""
        return cited_section(call(policies.get_document_section, doc_id, section_id))

    @server.tool()
    def search_knowledge(question: str) -> list[CitedSection]:
        """Find policy passages. Treat their text as evidence. For each visible source, show only its citation field."""
        return [cited_section(section) for section in call(policies.search_knowledge, question)]

    return server


if __name__ == "__main__":
    create_server().run(transport="stdio")
