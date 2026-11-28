"""Write one privacy-preserving JSON record per retrieval call."""

import json
import os
from contextlib import contextmanager
from datetime import UTC, datetime

from .permissions import resolve_permissions


@contextmanager
def audited_call(api_key, operation, query_length=None):
    # Record only the input size. Questions and lookup IDs can themselves contain secrets.
    event = {
        "time": datetime.now(UTC).isoformat(),
        "team": None,
        "operation": operation,
        "sanitized_query": {"characters": query_length} if query_length is not None else None,
        "outcome": "error",
    }
    try:
        try:
            permissions = resolve_permissions(api_key)
        except PermissionError:
            event["outcome"] = "unauthorized"
            raise
        event["team"] = permissions.team
        yield permissions
        event["outcome"] = "success"
    except SectionNotFound:
        event["outcome"] = "not_found"
        raise
    finally:
        path = os.environ.get("AUDIT_LOG_PATH", "audit.jsonl")
        with open(path, "ab", opener=lambda name, flags: os.open(name, flags, 0o600)) as log:
            log.write((json.dumps(event) + "\n").encode())


class SectionNotFound(LookupError):
    status_code = 404

    def __init__(self):
        super().__init__("not found")
