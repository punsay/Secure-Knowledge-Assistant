FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.12.22 /uv /usr/local/bin/uv
WORKDIR /app

COPY pyproject.toml uv.lock README.md ./
COPY src/ ./src/
RUN uv sync --locked --no-dev --no-editable

# The corpus loader looks for sample_docs/ in the working directory.
COPY sample_docs/ ./sample_docs/

EXPOSE 8000
CMD ["/app/.venv/bin/python", "-m", "uvicorn", "secure_knowledge_assistant.api:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000"]
