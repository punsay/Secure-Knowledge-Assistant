"""Server-side access rules for the assessment's demo keys."""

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
    return permissions
