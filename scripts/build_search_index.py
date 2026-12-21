#!/usr/bin/env python3
"""過去号の詳細ページから search-index.json を生成する。

使い方:
  python3 scripts/build_search_index.py
"""

from __future__ import annotations

import html as H
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ISSUES = ROOT / "issues"
OUT = ROOT / "search-index.json"

CAT_LABEL = {
    "service": "効率化サービス",
    "core": "根幹技術",
    "general": "汎用技術",
    "interest": "気になるキーワード",
}


def strip_tags(s: str) -> str:
    s = re.sub(r"<script\b[^>]*>.*?</script>", " ", s, flags=re.I | re.S)
    s = re.sub(r"<style\b[^>]*>.*?</style>", " ", s, flags=re.I | re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    s = H.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def first(pattern: str, text: str, flags: int = 0) -> str:
    m = re.search(pattern, text, flags)
    return m.group(1).strip() if m else ""


def parse_detail(path: Path, day: str, nn: str) -> dict | None:
    raw = path.read_text(encoding="utf-8", errors="replace")
    # CSSにも data-cat="service" がある。本文のタグだけを見る。
    visible = re.sub(r"<style\b[^>]*>.*?</style>", " ", raw, flags=re.I | re.S)
    visible = re.sub(r"<script\b[^>]*>.*?</script>", " ", visible, flags=re.I | re.S)
    cat = first(r'class="tag"[^>]*data-cat="([^"]+)"', visible) or first(
        r'data-cat="([^"]+)"', visible
    )
    title = first(r"<h1[^>]*>(.*?)</h1>", raw, re.S)
    title = strip_tags(title)
    if not title:
        title = first(r"<title>([^|<]+)", raw)
        title = title.replace("｜詳細", "").strip()
    if not title:
        return None

    pop = strip_tags(first(r'class="pop"[^>]*>(.*?)</span>', raw, re.S))
    source = strip_tags(first(r'class="source-label"[^>]*>(.*?)</span>', raw, re.S))
    body_html = first(r'class="body"[^>]*>(.*?)</div>\s*<a\s+class="cta"', raw, re.S)
    if not body_html:
        body_html = first(r'class="body"[^>]*>(.*?)</div>', raw, re.S)
    body = strip_tags(body_html)[:800]
    cta = first(r'class="cta"[^>]*href="([^"]+)"', raw)

    hay = " ".join(
        x for x in (day, nn, CAT_LABEL.get(cat, cat), title, pop, source, body) if x
    ).lower()

    return {
        "id": f"{day}/{nn}",
        "date": day,
        "n": nn,
        "cat": cat or "",
        "cat_label": CAT_LABEL.get(cat, cat or "—"),
        "title": title,
        "pop": pop or "—",
        "source": source or "",
        "summary": body[:180] + ("…" if len(body) > 180 else ""),
        "href": f"issues/{day}/{nn}.html",
        "issue_href": f"issues/issue-{day}.html",
        "url": cta or "",
        "text": hay,
    }


def main() -> int:
    items: list[dict] = []
    for day_dir in sorted(ISSUES.iterdir()):
        if not day_dir.is_dir():
            continue
        day = day_dir.name
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
            continue
        for path in sorted(day_dir.glob("*.html")):
            nn = path.stem
            if not re.fullmatch(r"\d{2}", nn):
                continue
            item = parse_detail(path, day, nn)
            if item:
                items.append(item)

    # newest first
    items.sort(key=lambda x: (x["date"], x["n"]), reverse=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "count": len(items),
        "items": items,
    }
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(items)} items)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
