"""Server-side access rules for the assessment's demo keys."""

import os
from pathlib import Path
from dataclasses import dataclass


@dataclass(frozen=True)
class Permissions:
    team: str
    allowed_document_teams: frozenset[str]


# Documents marked "all" are shared with every authenticated team.
_DEMO_PERMISSIONS = {
    "hr_key": Permissions("hr", frozenset({"hr", "all"})),
    "finance_key": Permissions("finance", frozenset({"finance", "all"})),
    "general_key": Permissions("general", frozenset({"all"})),
}


def resolve_permissions(api_key: str | None) -> Permissions:
    """Return the access granted by a demo key or raise PermissionError."""
    permissions = _DEMO_PERMISSIONS.get(api_key) if api_key else None
    if permissions is None:
        raise PermissionError("Invalid API key")
    revoked_file = os.environ.get("SKA_REVOKED_KEYS_FILE")
    if revoked_file and api_key in Path(revoked_file).read_text().splitlines():
        raise PermissionError("Invalid API key")
    return permissions
