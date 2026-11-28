"""Load current policy sections from the repository's sample_docs directory."""

import re
from pathlib import Path

from .parser import PolicySection, parse_policy


def load_current_policies() -> dict[str, list[PolicySection]]:
    paths = sorted(Path("sample_docs").glob("*.md"))
    if not paths:
        raise ValueError("Expected Markdown policies in sample_docs/")

    current: dict[str, list[PolicySection]] = {}
    versions: dict[str, tuple[int, ...]] = {}
    for path in paths:
        sections = parse_policy(path)
        if not sections:
            raise ValueError(f"{path}: policy has no sections")
        policy = sections[0]
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)*", policy.version):
            raise ValueError(f"{path}: expected a numeric policy version")
        # Compare numeric parts so version 1.10 sorts after 1.2.
        version = tuple(int(part) for part in policy.version.split("."))
        current_version = versions.get(policy.doc_id)
        if current_version is None or version > current_version:
            current[policy.doc_id] = sections
            versions[policy.doc_id] = version
        elif version == current_version:
            raise ValueError(f"{path}: duplicate current version for {policy.doc_id}")

    return current


if __name__ == "__main__":
    policies = load_current_policies()
    for doc_id, sections in policies.items():
        print(f"{doc_id} v{sections[0].version}")
    print(f"{len(policies)} current documents")
