"""Loads editable Markdown source for the dossier's PDF content."""
from __future__ import annotations

import re
from pathlib import Path


CONTENT_DIR = Path(__file__).resolve().parents[1] / "conteudo"


def _table_row(line: str) -> list[str]:
    value = line.strip()
    if value.startswith("|"):
        value = value[1:]
    if value.endswith("|"):
        value = value[:-1]
    return [cell.replace("\\|", "|").strip() for cell in re.split(r"(?<!\\)\|", value)]


def _content_blocks(lines: list[str]):
    blocks: list[list[str]] = []
    current: list[str] = []
    for line in lines:
        if not line.strip():
            if current:
                blocks.append(current)
                current = []
        else:
            current.append(line.rstrip())
    if current:
        blocks.append(current)

    parsed = []
    for block in blocks:
        if all(line.lstrip().startswith("|") for line in block):
            rows = [_table_row(line) for line in block]
            rows = [row for row in rows if not all(re.fullmatch(r"[:\- ]+", cell or "") for cell in row)]
            parsed.append(("table", rows))
        elif all(line.lstrip().startswith("- ") for line in block):
            parsed.extend(("bullet", line.lstrip()[2:].strip()) for line in block)
        else:
            parsed.append(" ".join(line.strip() for line in block))
    return parsed


def load_document(filename: str) -> tuple[str, str, list[tuple[str, object]]]:
    """Read a dossier Markdown file as title, subtitle, and layout-neutral sections."""
    path = CONTENT_DIR / Path(filename).with_suffix(".md").name
    lines = path.read_text(encoding="utf-8").splitlines()
    title = None
    subtitle = ""
    sections: list[tuple[str, object]] = []
    current_heading = None
    current_lines: list[str] = []

    def flush() -> None:
        nonlocal current_lines
        if current_heading is not None:
            blocks = _content_blocks(current_lines)
            sections.append((current_heading, blocks))
        current_lines = []

    for line in lines:
        if line.startswith("# ") and title is None:
            title = line[2:].strip()
        elif line.startswith("> ") and not sections and current_heading is None:
            subtitle = line[2:].strip()
        elif line.startswith("## "):
            flush()
            current_heading = line[3:].strip()
        elif current_heading is not None:
            current_lines.append(line)
    flush()
    if title is None:
        raise ValueError(f"Markdown content has no H1 title: {path}")
    return title, subtitle, sections
