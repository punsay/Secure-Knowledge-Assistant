#!/bin/sh
set -eu
cd "$(dirname "$0")"
# Only the connection may supply the caller identity. A missing key stays empty.
readonly ska_connection_key="${SKA_API_KEY-}"
if [ -f .env ]; then
    set -a
    . ./.env
    set +a
fi
export SKA_API_KEY="$ska_connection_key"
exec .venv/bin/python -m secure_knowledge_assistant.mcp_server
