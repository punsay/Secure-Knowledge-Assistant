"""Read policy metadata and turn Markdown headings into passages that can be cited."""

import argparse
import json
import re
from collections.abc import Iterator
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import quote

import yaml


@dataclass(frozen=True)
class PolicySection:
    """One passage, with its source details and a readable citation label."""

    doc_id: str
    title: str
    team: str
    date: str
    version: str
    status: str | None
    heading: str
    text: str
    section_id: str


def _heading_passages(parts: list[str]) -> Iterator[tuple[str, str]]:
    # Splitting with a captured heading gives [introduction, heading, text, ...].
    # Pair the headings with their text without copying the list into two slices.
    for index in range(1, len(parts), 2):
        yield parts[index].strip(), parts[index + 1]


def _section_chunks(doc_id: str, chapter: str, body: str) -> Iterator[tuple[str, str, str]]:
    """Yield the ID path, citation label, and text for each passage."""
    chapter_key = quote(chapter.casefold(), safe="")
    if doc_id != "all-employee-handbook":
        yield chapter_key, chapter, body.strip()
        return

    # Handbook numbers form IDs such as 1/1.2, even if the title wording changes.
    numbered = re.match(r"^(\d+)\.\s+", chapter)
    if numbered:
        chapter_key = numbered.group(1)
    parts = re.split(r"^###[ \t]+(\d+(?:\.\d+)+[ \t]+[^\n]+)$", body, flags=re.MULTILINE)
    intro = parts[0].strip()
    if intro:
        yield chapter_key, chapter, intro
    for subsection, passage in _heading_passages(parts):
        number = subsection.split(maxsplit=1)[0]
        yield f"{chapter_key}/{number}", f"{chapter} → {subsection}", passage.strip()


def parse_policy(path: Path) -> list[PolicySection]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError(f"{path}: expected YAML front matter between --- lines")
    end = lines.index("---", 1)
    # Keep version labels such as 1.10 exactly as written.
    metadata = yaml.load("\n".join(lines[1:end]), Loader=yaml.BaseLoader)
    required = ("doc_id", "title", "team", "date", "version")
    if not isinstance(metadata, dict):
        raise ValueError(f"{path}: expected a mapping of policy metadata")
    fields = {}
    for key in required:
        value = metadata.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{path}: expected a value for {key}")
        fields[key] = value

    body = "\n".join(lines[end + 1:])
    parts = re.split(r"^##[ \t]+(.+)$", body, flags=re.MULTILINE)
    sections = []
    seen_ids = set()
    doc_id = fields["doc_id"]
    # Encode the ID once so a slash in its name cannot become a path separator.
    document_key = quote(doc_id, safe="")
    for chapter, body_text in _heading_passages(parts):
        for key, heading, text in _section_chunks(doc_id, chapter, body_text):
            section_id = f"{document_key}/{key}"
            if section_id in seen_ids:
                raise ValueError(f"{path}: duplicate section ID {section_id}")
            seen_ids.add(section_id)
            section = PolicySection(
                **fields,
                status=metadata.get("status"),
                heading=heading,
                text=text,
                section_id=section_id,
            )
            sections.append(section)
    return sections


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("files", nargs="+", type=Path)
    cli.add_argument("--heading", help="Print only sections with this heading")
    args = cli.parse_args()
    for path in args.files:
        for section in parse_policy(path):
            if args.heading is None or section.heading == args.heading:
                print(json.dumps(asdict(section), ensure_ascii=False))
