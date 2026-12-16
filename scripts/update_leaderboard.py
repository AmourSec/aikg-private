#!/usr/bin/env python3
"""Generate docs/leaderboard.md (root-level leaderboard page, updated daily).

Data sources:
- Git-tracked Markdown front matter (`authors`, `updated`) -> document contribution ranking.
- Optional anonymous pageview snapshot (docs/assets/data/pageviews.json) when the
  self-hosted analytics service is connected. No external service is called here.

Both contribution and popularity rankings support:
- 全部（累计）
- 自然月（当月 1 日至月末）
- 半年度（自然半年：1–6 月 / 7–12 月）
- 年度（当年 1 月 1 日至 12 月 31 日）

Pageview snapshot schema (optional):
    pages:
      "knowledge/...": 123            # 全部累计
    periods:
      month:
        "knowledge/...": 12           # 自然月
      half_year:
        "knowledge/...": 45           # 半年度
      year:
        "knowledge/...": 80           # 年度
"""

from __future__ import annotations

import calendar
import sys
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
OUTPUT = DOCS / "leaderboard.md"
PAGEVIEW_SNAPSHOT = DOCS / "assets" / "data" / "pageviews.json"
TZ = timezone(timedelta(hours=8))
EXCLUDED_DIRS = {Path("knowledge/99-templates")}
PERIOD_KEYS = ("all", "month", "half_year", "year")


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


def parse_date(value: str) -> date | None:
    try:
        return date.fromisoformat(value[:10])
    except (TypeError, ValueError):
        return None


def period_windows(now: datetime) -> dict[str, dict[str, Any]]:
    today = now.date()
    month_start = today.replace(day=1)
    month_end = today.replace(day=calendar.monthrange(today.year, today.month)[1])
    if today.month <= 6:
        half_start = date(today.year, 1, 1)
        half_end = date(today.year, 6, 30)
        half_label = f"{today.year} H1"
    else:
        half_start = date(today.year, 7, 1)
        half_end = date(today.year, 12, 31)
        half_label = f"{today.year} H2"
    year_start = date(today.year, 1, 1)
    year_end = date(today.year, 12, 31)

    def window(title: str, start: date | None = None, end: date | None = None) -> dict[str, Any]:
        return {
            "title": title,
            "start": start,
            "end": end,
            "range": f"{start} 至 {end}" if start and end else "",
        }

    return {
        "all": window("全部"),
        "month": window(f"自然月（{today.year}-{today.month:02d}）", month_start, month_end),
        "half_year": window(f"半年度（{half_label}）", half_start, half_end),
        "year": window(f"年度（{today.year}）", year_start, year_end),
    }


def parse_views(value: Any) -> dict[str, int]:
    if not isinstance(value, dict):
        return {}
    result: dict[str, int] = {}
    for key, count in value.items():
        if isinstance(count, (int, float)) and not isinstance(count, bool):
            result[str(key)] = int(count)
    return result


def load_pageviews() -> dict[str, dict[str, int]]:
    result: dict[str, dict[str, int]] = {key: {} for key in PERIOD_KEYS}
    if not PAGEVIEW_SNAPSHOT.is_file():
        return result
    try:
        data = yaml.safe_load(PAGEVIEW_SNAPSHOT.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError:
        return result
    if not isinstance(data, dict):
        return result

    if "pages" in data:
        result["all"] = parse_views(data.get("pages"))

    periods = data.get("periods") if isinstance(data.get("periods"), dict) else {}
    aliases = {
        "month": ("month", "monthly", "natural_month"),
        "half_year": ("half_year", "half-year", "halfyear"),
        "year": ("year", "yearly", "annual"),
    }
    for key, names in aliases.items():
        for source in (periods, data):
            if not isinstance(source, dict):
                continue
            found = next((source[name] for name in names if name in source), None)
            if found is not None:
                result[key] = parse_views(found)
                break
    return result


def contribution_rows(
    docs: list[dict[str, Any]], start: date | None, end: date | None
) -> tuple[list[tuple[str, int]], dict[str, str]]:
    author_counts: Counter[str] = Counter()
    author_latest: dict[str, str] = {}
    for doc in docs:
        updated = parse_date(doc["updated"])
        if start is not None and (updated is None or updated < start or updated > end):
            continue
        for author in doc["authors"]:
            author_counts[author] += 1
            if doc["updated"] > author_latest.get(author, ""):
                author_latest[author] = doc["updated"]
    rows = sorted(author_counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return rows, author_latest


def cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def append_contribution_table(
    lines: list[str], rows: list[tuple[str, int]], author_latest: dict[str, str]
) -> None:
    lines.extend(
        [
            "| 排名 | 作者 | 贡献文档数 | 最近更新 |",
            "| ---: | --- | ---: | --- |",
        ]
    )
    if not rows:
        lines.append("| - | 本周期暂无数据 | - | - |")
        return
    for rank, (author, count) in enumerate(rows, 1):
        lines.append(f"| {rank} | {cell(author)} | {count} | {author_latest.get(author, '-')} |")


def append_popular_table(
    lines: list[str], docs: list[dict[str, Any]], views: dict[str, int]
) -> None:
    if not views:
        lines.append(
            "匿名浏览统计服务（自托管、无需登录、按天匿名哈希去重）尚未接入，接入后将在此展示本周期累计浏览量 Top 10。"
        )
        return
    by_rel = {doc["rel"]: doc for doc in docs}
    ranked = sorted(views.items(), key=lambda kv: (-kv[1], kv[0]))
    lines.extend(["| 排名 | 文章 | 累计浏览量 |", "| ---: | --- | ---: |"])
    shown = 0
    for rel, count in ranked:
        rel_clean = rel.lstrip("/")
        candidates = [rel_clean, rel_clean + ".md", rel_clean.rstrip("/") + "/index.md"]
        match = next((c for c in candidates if c in by_rel), None)
        if not match:
            continue
        if shown >= 10:
            break
        shown += 1
        lines.append(f"| {shown} | [{cell(by_rel[match]['title'])}]({match}) | {count} |")
    if shown == 0:
        lines.append("| - | 快照路径尚未匹配到当前文档结构 | - |")


def render() -> str:
    now = datetime.now(TZ)
    docs = collect_docs()
    windows = period_windows(now)
    pageviews = load_pageviews()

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
        "本页面与一级目录同级，由定时任务**每日自动更新**。当前数据源为 Git 中 Markdown 文档的 front matter 元数据（`authors`、`updated`）与匿名浏览量快照；贡献榜和热门文章均按**全部、自然月、半年度、年度**统计。“有用”/评论等互动数据待统一认证（SSO）接入后纳入。",
        "",
        f"> 更新时间：{now.strftime('%Y-%m-%d %H:%M')}（UTC+8）",
        "",
        "## 文档贡献榜",
    ]
    for key in PERIOD_KEYS:
        window = windows[key]
        lines.extend(["", f"### {window['title']}", ""])
        if window["range"]:
            lines.extend([f"统计范围：{window['range']}", ""])
        rows, author_latest = contribution_rows(docs, window["start"], window["end"])
        append_contribution_table(lines, rows, author_latest)

    lines.extend(["", "## 热门文章"])
    for key in PERIOD_KEYS:
        window = windows[key]
        lines.extend(["", f"### {window['title']}", ""])
        if window["range"]:
            lines.extend([f"统计范围：{window['range']}", ""])
        append_popular_table(lines, docs, pageviews.get(key, {}))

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

    lines.extend(
        [
            "",
            "## 说明",
            "",
            "- 统计周期：自然月为当月 1 日至月末；半年度为自然半年（1–6 月 / 7–12 月）；年度为 1 月 1 日至 12 月 31 日。",
            "- 贡献榜当前基于文档 front matter 的 `authors` 与 `updated` 统计，后续可结合 Git 提交记录细化；热度榜基于匿名浏览统计周期快照。",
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
