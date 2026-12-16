#!/usr/bin/env python3
"""Generate docs/leaderboard.md (root-level leaderboard page, updated daily).

Data sources:
- Git-tracked Markdown front matter (`authors`, `updated`) -> document contribution ranking.
- Optional anonymous pageview snapshot (docs/assets/data/pageviews.json) when the
  self-hosted analytics service is connected. No external service is called here.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUTPUT = DOCS / "leaderboard.md"
PAGEVIEW_SNAPSHOT = DOCS / "assets" / "data" / "pageviews.json"
TZ = timezone(timedelta(hours=8))
EXCLUDED_DIRS = {Path("knowledge/99-templates")}


def front_matter(path: Path) -> tuple[dict[str, Any], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}, text
    try:
        _, raw, body = text.split("---", 2)
    except ValueError:
        return {}, text
    data = yaml.safe_load(raw)
    return (data if isinstance(data, dict) else {}), body


def collect_docs() -> list[dict[str, Any]]:
    docs: list[dict[str, Any]] = []
    for path in sorted(DOCS.rglob("*.md")):
        rel = path.relative_to(DOCS)
        if path == OUTPUT or any(rel.is_relative_to(ex) for ex in EXCLUDED_DIRS):
            continue
        meta, _ = front_matter(path)
        authors = meta.get("authors") or []
        if not isinstance(authors, list):
            authors = []
        docs.append(
            {
                "rel": rel.as_posix(),
                "title": str(meta.get("title") or path.stem),
                "authors": [str(a) for a in authors],
                "updated": str(meta.get("updated") or ""),
            }
        )
    return docs


def load_pageviews() -> dict[str, int]:
    if not PAGEVIEW_SNAPSHOT.is_file():
        return {}
    try:
        data = yaml.safe_load(PAGEVIEW_SNAPSHOT.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return {}
    pages = data.get("pages") if isinstance(data, dict) else None
    if not isinstance(pages, dict):
        return {}
    return {str(k): int(v) for k, v in pages.items() if isinstance(v, (int, float))}


def cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def render() -> str:
    now = datetime.now(TZ)
    docs = collect_docs()
    author_counts: Counter[str] = Counter()
    author_latest: dict[str, str] = {}
    for doc in docs:
        for author in doc["authors"]:
            author_counts[author] += 1
            if doc["updated"] > author_latest.get(author, ""):
                author_latest[author] = doc["updated"]

    lines = [
        "---",
        "title: 排行榜单",
        "status: reviewed",
        "owner: 知识库维护组",
        "authors:",
        "  - 张三(z00654321)",
        f"updated: {now.strftime('%Y-%m-%d')}",
        "---",
        "",
        "# 排行榜单",
        "",
        "本页面与一级目录同级，由定时任务**每日自动更新**。当前数据源为 Git 中 Markdown 文档的 front matter 元数据（`authors`、`updated`）；匿名浏览统计服务接入后再纳入热门文章数据，“有用”/评论等互动数据待统一认证（SSO）接入后纳入。",
        "",
        f"> 更新时间：{now.strftime('%Y-%m-%d %H:%M')}（UTC+8）",
        "",
        "## 文档贡献榜",
        "",
        "| 排名 | 作者 | 贡献文档数 | 最近更新 |",
        "| ---: | --- | ---: | --- |",
    ]
    for rank, (author, count) in enumerate(
        sorted(author_counts.items(), key=lambda kv: (-kv[1], kv[0])), 1
    ):
        lines.append(f"| {rank} | {cell(author)} | {count} | {author_latest.get(author, '-')} |")
    if not author_counts:
        lines.append("| - | 暂无数据 | - | - |")

    lines.extend(
        [
            "",
            "## 最近更新文档",
            "",
            "| 文档 | 作者 | 更新时间 |",
            "| --- | --- | --- |",
        ]
    )
    recent = sorted(docs, key=lambda d: (d["updated"], d["rel"]), reverse=True)[:10]
    for doc in recent:
        authors = "、".join(doc["authors"]) or "-"
        lines.append(
            f"| [{cell(doc['title'])}]({doc['rel']}) | {cell(authors)} | {doc['updated'] or '-'} |"
        )

    lines.extend(["", "## 热门文章", ""])
    pageviews = load_pageviews()
    if pageviews:
        by_rel = {doc["rel"]: doc for doc in docs}
        ranked = sorted(pageviews.items(), key=lambda kv: (-kv[1], kv[0]))[:10]
        lines.extend(["| 排名 | 文章 | 累计浏览量 |", "| ---: | --- | ---: |"])
        shown = 0
        for rel, views in ranked:
            rel_clean = rel.lstrip("/")
            candidates = [rel_clean, rel_clean + ".md", rel_clean.rstrip("/") + "/index.md"]
            match = next((c for c in candidates if c in by_rel), None)
            if not match:
                continue
            shown += 1
            lines.append(f"| {shown} | [{cell(by_rel[match]['title'])}]({match}) | {views} |")
        if shown == 0:
            lines.append("| - | 快照路径尚未匹配到当前文档结构 | - |")
    else:
        lines.append(
            "匿名浏览统计服务（自托管、无需登录、按天匿名哈希去重）尚未接入，接入后将在此展示累计浏览量 Top 10。"
        )

    lines.extend(
        [
            "",
            "## 说明",
            "",
            "- 指标以质量与贡献为导向，不唯浏览量排行；后续将综合贡献、收到的“有用”数、高质量答疑等。",
            "- 规则与更新流程见 [知识库迭代更新准则（必读）](guidelines.md)。",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    content = render()
    if OUTPUT.is_file() and OUTPUT.read_text(encoding="utf-8") == content:
        print("leaderboard unchanged")
        return 0
    OUTPUT.write_text(content, encoding="utf-8")
    print(f"updated {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
