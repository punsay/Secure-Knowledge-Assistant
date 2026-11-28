# Secure Knowledge Assistant

Secure Knowledge Assistant answers employee policy questions using sections the caller
has permission to read. Each supported answer cites its document, version and heading.
You can ask through the HTTP API or use the policy tools in Claude Desktop.

## Run the API with Docker

With Docker Compose installed, run `cp -n .env.example .env` from the repository
root to create the local settings file if needed. Set `OPENAI_API_KEY` in your local `.env` and run
`docker compose up` from the repository root. Optional model overrides use
`OPENAI_CHAT_MODEL` and `OPENAI_EMBEDDING_MODEL`. Use the curl example below
in a second terminal after the service reports `Application startup complete`.
The service is reachable on your computer at `127.0.0.1:8000`. To read the latest audit records, run
`docker compose exec assistant tail -n 5 /var/log/assistant/audit.jsonl`.
The named volume keeps the records after `docker compose down`.

To enable revocation in Docker, set `SKA_REVOKED_KEYS_FILE` in your local
`.env` to the absolute path of your existing private revoked-keys file.
Start with `docker compose -f compose.yaml -f compose.revocation.yaml up`.
This mounts the file read-only at `/run/secrets/revoked-keys`.

In a second terminal, send the caller's demo key in the `X-API-Key` header:

```sh
curl -i http://127.0.0.1:8000/ask \
  -H 'Content-Type: application/json' -H 'X-API-Key: hr_key' \
  -d '{"question":"How many days of annual leave do employees get?"}'
```

The response has an `answer` and a `citations` list. Each citation identifies the title, version, heading, and section ID of a supporting passage. Removing the key header returns HTTP 401. The same server exposes all three MCP tools at `/mcp` using Streamable HTTP and the same header. The Claude Desktop launcher continues to use its connection environment.

Repeat the request with `general_key`. HR should receive **24 days** with the
**Leave Policy v2.0 → Annual Leave** citation. General should receive
`{"answer":"I don't know","citations":[]}`. Stop Docker with `docker compose down`.

## Run the API locally with Python

Use Python 3.12 and the uv package manager. Run `uv sync --locked` to install the
versions recorded in `uv.lock`. Configure the same local `.env` described above.
Choose one startup method at a time because both use port 8000.

From the repository root, load the model settings and start the local server:

```sh
set -a
. ./.env
set +a
.venv/bin/python -m uvicorn secure_knowledge_assistant.api:create_app --factory
```

To enable revocation, set `SKA_REVOKED_KEYS_FILE` to the absolute path of a private, readable file outside the repository before starting the service. Start with an empty file. Add one revoked demo key per line. Each access check reads the file, so the next request sees the change. Configure the same file for Claude Desktop when using both interfaces.

Run `.venv/bin/python -m unittest discover -s tests` to check both transports. The HTTP tests exercise A5 and A6 on all four operations, confirm rejection before retrieval, check the audit outcomes, and verify that a General caller cannot read the HR leave section.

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

## How the assistant finds evidence

1. The loader reads Markdown policies from `sample_docs/` and keeps the latest
   version of each document ID. The Employee Handbook is split into subsections
   with their parent chapter in the citation. Stable section IDs let callers
   look up a passage directly.
2. The server resolves the team from the caller’s key before searching. All
   three demo keys can read shared policies. `hr_key` also grants access to HR
   policies and `finance_key` to Finance policies. The same rules apply to
   source listing and section lookup. Restricted and missing sections both
   return a generic “not found” result.
3. Embeddings represent the meaning of text as numbers. The search compares
   the question with permitted passages, reranks candidates using text matches,
   and uses a chat model to filter the shortlist for relevance. The LangGraph
   workflow shown above treats passages as evidence and checks whether they
   support an answer to the original question.

Audit records include the time, operation, team when known, outcome and input
character count. Raw questions, credentials and passage text stay out of these records.

## Evaluation status

The [implementation checklist](IMPLEMENTATION_CHECKLIST.md) tracks the remaining
assessment work. The formal evaluation report is pending. It will cover retrieval
in the first five results and cited answer accuracy for 35 questions, nine refusal
checks and six access-control checks. The answer key is used separately for scoring
and stays outside retrieval and model inputs.
