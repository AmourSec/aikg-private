#!/usr/bin/env python3
"""Validate the internal knowledge base content rules.

Checks:
1. Every Markdown file under docs/ has YAML front matter with title, status, owner,
   updated and a non-empty authors list.
2. Every author matches 姓名(工号), half-width parentheses, employee id = letter + 8 digits.
3. The singular `author` field is not used in front matter.
4. Relative Markdown/image links resolve to existing files.
5. Required root entries exist and every business-materials/<subdir>/ has index.md.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

AUTHOR_RE = re.compile(r"^[^()\s]+\([A-Za-z][0-9]{8}\)$")
REQUIRED_FIELDS = ("title", "status", "owner", "updated", "authors")
REQUIRED_PATHS = (
    "index.md",
    "guidelines.md",
    "leaderboard.md",
    "onboarding/index.md",
    "knowledge/index.md",
    "business-materials/index.md",
    "insights/index.md",
    "modeling-simulation/index.md",
    "patents/index.md",
)
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"```.*?```", re.S)
INLINE_CODE_RE = re.compile(r"`[^`]*`")


def strip_code(text: str) -> str:
    text = FENCE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def parse_front_matter(text: str, path: Path):
    if not text.startswith("---\n"):
        return None, text, f"{path}: missing YAML front matter"
    try:
        _, fm, body = text.split("---", 2)
    except ValueError:
        return None, text, f"{path}: unclosed YAML front matter"
    try:
        data = yaml.safe_load(fm)
    except yaml.YAMLError as exc:
        return None, text, f"{path}: invalid YAML front matter: {exc}"
    if not isinstance(data, dict):
        return None, text, f"{path}: front matter is not a mapping"
    return data, body, None


def main() -> int:
    errors: list[str] = []
    md_files = sorted(DOCS.rglob("*.md"))
    if not md_files:
        print("No Markdown files found under docs/", file=sys.stderr)
        return 1

    for rel in REQUIRED_PATHS:
        if not (DOCS / rel).is_file():
            errors.append(f"missing required file: docs/{rel}")

    business_materials = DOCS / "business-materials"
    if business_materials.is_dir():
        for sub in sorted(p for p in business_materials.iterdir() if p.is_dir()):
            if not (sub / "index.md").is_file():
                errors.append(f"business-materials directory missing index.md: {sub.relative_to(ROOT)}")

    for path in md_files:
        text = path.read_text(encoding="utf-8")
        data, body, err = parse_front_matter(text, path)
        if err:
            errors.append(err)
            continue
        for field in REQUIRED_FIELDS:
            if field not in data or data[field] in (None, "", []):
                errors.append(f"{path}: missing required front matter field `{field}`")
        if "author" in data:
            errors.append(f"{path}: use `authors` list instead of `author`")
        authors = data.get("authors")
        if authors is not None:
            if not isinstance(authors, list) or not authors:
                errors.append(f"{path}: `authors` must be a non-empty list")
            else:
                for author in authors:
                    if not isinstance(author, str) or not AUTHOR_RE.fullmatch(author):
                        errors.append(
                            f"{path}: invalid author {author!r}; expected 姓名(工号) "
                            "with half-width parentheses and id letter + 8 digits"
                        )
        for match in LINK_RE.finditer(strip_code(body)):
            target = match.group(1).strip()
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            target = target.split("#", 1)[0].split("?", 1)[0]
            if not target or target.startswith("/"):
                continue
            dest = (path.parent / target).resolve()
            if not dest.exists():
                errors.append(f"{path}: broken relative link -> {target}")

    if errors:
        print(f"Knowledge base validation failed with {len(errors)} error(s):", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print(f"Knowledge base validation passed: {len(md_files)} Markdown files checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
