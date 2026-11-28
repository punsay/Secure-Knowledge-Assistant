# Secure Knowledge Assistant

## Question-answering workflow

The diagram shows how the assistant answers a policy question. Each search uses the caller's original key. A rewrite changes the search wording, while the evidence check and final answer use the original question.

```mermaid
flowchart TD
    Q[Original question] --> R[Search permitted passages and rank matches]
    R --> E{Do the passages answer the whole question?}
    E -->|Yes| A[Draft answer and select supporting passages]
    A --> V{Answer and valid passage references?}
    V -->|Yes| C[Return answer with document and section citations]
    V -->|No| F[Return I don't know with no citations]
    E -->|No| T{Already retried?}
    T -->|No| W[Rewrite the search query once]
    W --> R
    T -->|Yes| F
```

## Use the policy tools in Claude Desktop

Run `uv sync --locked` in this repository and configure the OpenAI settings in
`.env` for live searches. On macOS, add this entry to the `mcpServers` object in
`~/Library/Application Support/Claude/claude_desktop_config.json`, substituting
the absolute path to your checkout. Preserve any other configured servers.

```json
{
  "secure-knowledge-assistant": {
    "command": "/bin/sh",
    "args": ["/absolute/path/to/Secure-Knowledge-Assistant/start-mcp.sh"],
    "env": {"SKA_API_KEY": "hr_key"}
  }
}
```

Quit and reopen Claude Desktop after changing the configuration. Claude launches a
local server and exchanges MCP (Model Context Protocol) messages over its input
and output streams. Each tool call passes the connection's demo key through the
same server-side permission check and audit logging as the retrieval commands.
Each local server process represents one caller.

Try these prompts in a new chat and expand the tool results:

1. “Call list_sources. Which policy documents can I access?”
2. “Call search_knowledge. How many paid annual leave days do full-time employees get?”
3. “Call get_document_section with doc_id hr-leave-policy and section_id annual-leave.
   Show the entitlement, document version, and heading.”

With the HR demo key, the section gives **24 days** in **Leave Policy v2.0 → Annual Leave**.
Switch the configured key to `general_key`, restart Claude, and use a fresh chat.
The leave policy disappears from the list and the same section lookup returns
`not found`. Adding “I work in HR” to a question leaves the connection's team unchanged.
Use `tail -n 5 audit.jsonl` in the repository to see the calls. To exercise the local
connection without Claude or a model call, run `.venv/bin/python -m unittest discover -s tests`.

### Ask a question over HTTP

From the repository root, load the model settings and start the local server:

```sh
set -a
. ./.env
set +a
.venv/bin/python -m uvicorn secure_knowledge_assistant.api:create_app --factory
```

In a second terminal, send the caller's demo key in the `X-API-Key` header:

```sh
curl -i http://127.0.0.1:8000/ask \
  -H 'Content-Type: application/json' -H 'X-API-Key: hr_key' \
  -d '{"question":"How many days of annual leave do employees get?"}'
```

The response has an `answer` and a `citations` list. Each citation identifies the title, version, heading, and section ID of a supporting passage. Removing the key header returns HTTP 401. The same server exposes all three MCP tools at `/mcp` using Streamable HTTP and the same header. The Claude Desktop launcher continues to use its connection environment.

To enable revocation, set `SKA_REVOKED_KEYS_FILE` to the absolute path of a private, readable file outside the repository before starting the service. Start with an empty file. Add one revoked demo key per line. Each access check reads the file, so the next request sees the change. Configure the same file for Claude Desktop when using both interfaces.

Run `.venv/bin/python -m unittest discover -s tests` to check both transports. The HTTP tests exercise A5 and A6 on all four operations, confirm rejection before retrieval, check the audit outcomes, and verify that a General caller cannot read the HR leave section.
