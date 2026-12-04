#!/usr/bin/env python3
"""号のファイル構成と必須リンクを簡易検証する。

使い方:
  python3 scripts/validate_issue.py              # 今日（JST）・現行スキーマ（12件）
  python3 scripts/validate_issue.py 2026-12-04
  python3 scripts/validate_issue.py 2026-11-30 --legacy  # 旧9件号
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

CATS_LEGACY = ("service", "core", "general")
CATS_CURRENT = ("service", "core", "general", "interest")


def today_jst() -> str:
    return datetime.now(JST).strftime("%Y-%m-%d")


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)


def ok(msg: str) -> None:
    print(f"OK: {msg}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a daily issue")
    parser.add_argument("date", nargs="?", help="YYYY-MM-DD (default: today JST)")
    parser.add_argument(
        "--legacy",
        action="store_true",
        help="旧形式（分野3×3=9件）。気になるキーワードなし",
    )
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
    has_interest = 'data-cat="interest"' in list_html
    has_10 = (detail_dir / "10.html").is_file()
    if args.legacy:
        legacy = True
    elif has_interest or has_10:
        legacy = False
    else:
        legacy = True

    cats = CATS_LEGACY if legacy else CATS_CURRENT
    detail_n = 9 if legacy else 12
    if legacy:
        ok("schema legacy (9 items)")
    else:
        ok("schema current (12 items, interest)")

    for cat in cats:
        if f'data-cat="{cat}"' not in list_html:
            fail(f"list missing data-cat={cat}")
            errors += 1
        else:
            ok(f"list has category {cat}")

    for n in range(1, detail_n + 1):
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
