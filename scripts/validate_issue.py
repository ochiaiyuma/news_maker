#!/usr/bin/env python3
"""号のファイル構成と必須リンクを簡易検証する。

使い方:
  python3 scripts/validate_issue.py              # 今日（JST）
  python3 scripts/validate_issue.py 2026-11-30
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
ISSUES = ROOT / "issues"
INDEX = ROOT / "index.html"
JST = ZoneInfo("Asia/Tokyo")


def today_jst() -> str:
    return datetime.now(JST).strftime("%Y-%m-%d")


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)


def ok(msg: str) -> None:
    print(f"OK: {msg}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a daily issue")
    parser.add_argument("date", nargs="?", help="YYYY-MM-DD (default: today JST)")
    args = parser.parse_args()
    day = args.date or today_jst()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
        fail(f"invalid date: {day}")
        return 2

    errors = 0
    list_path = ISSUES / f"issue-{day}.html"
    detail_dir = ISSUES / day

    if not list_path.is_file():
        fail(f"missing {list_path.relative_to(ROOT)}")
        return 1
    ok(f"list {list_path.relative_to(ROOT)}")

    list_html = list_path.read_text(encoding="utf-8")
    for cat in ("service", "core", "general"):
        if f'data-cat="{cat}"' not in list_html:
            fail(f"list missing data-cat={cat}")
            errors += 1
        else:
            ok(f"list has category {cat}")

    for n in range(1, 10):
        nn = f"{n:02d}"
        path = detail_dir / f"{nn}.html"
        if not path.is_file():
            fail(f"missing {path.relative_to(ROOT)}")
            errors += 1
            continue
        html = path.read_text(encoding="utf-8")
        if f'href="{day}/{nn}.html"' not in list_html:
            fail(f"list does not link to {day}/{nn}.html")
            errors += 1
        if 'class="cta"' not in html and "元記事" not in html:
            fail(f"{nn}.html missing source CTA")
            errors += 1
        if "http://" not in html and "https://" not in html:
            fail(f"{nn}.html missing http(s) URL")
            errors += 1
        else:
            ok(f"detail {nn}.html")

    if not INDEX.is_file():
        fail("missing index.html")
        errors += 1
    else:
        index = INDEX.read_text(encoding="utf-8")
        if f"issue-{day}.html" not in index:
            fail(f"index.html missing link to issue-{day}.html")
            errors += 1
        else:
            ok("index.html links to this issue")

    if errors:
        fail(f"{errors} error(s) for {day}")
        return 1
    print(f"PASS: issue {day}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
