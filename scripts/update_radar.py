#!/usr/bin/env python3
"""Thoughtworks Technology Radar を取得・保存し、前回との差分を出す。

使い方:
  python3 scripts/update_radar.py
  python3 scripts/update_radar.py --from-file sources/thoughtworks-radar/history/vol-35-2026-11.json

差分（new / moved / removed）は changes/ に書き、調査キューとしても使う。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RADAR_DIR = ROOT / "sources" / "thoughtworks-radar"
HISTORY = RADAR_DIR / "history"
CURRENT = RADAR_DIR / "current.json"
META = RADAR_DIR / "meta.json"
CHANGES_DIR = RADAR_DIR / "changes"

# 公式ページ（人間確認用）と、正規化済み blip データ（差分用）
OFFICIAL_URL = "https://www.thoughtworks.com/radar"
ARCHIVE_README = (
    "https://raw.githubusercontent.com/setchy/thoughtworks-tech-radar-volumes/main/README.md"
)


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "knowledge-work-news-agent/1.0"})
    with urllib.request.urlopen(req, timeout=60) as res:
        return res.read()


def resolve_latest_json_url() -> str:
    """README の volumes-latest-json リンクから最新巻 JSON URL を解決する。"""
    text = fetch(ARCHIVE_README).decode("utf-8", errors="replace")
    m = re.search(
        r"\[volumes-latest-json\]:\s*(https://raw\.githubusercontent\.com/\S+\.json)",
        text,
    )
    if not m:
        raise RuntimeError("volumes-latest-json not found in archive README")
    return m.group(1).strip()


def normalize_blips(raw) -> list[dict]:
    if isinstance(raw, dict) and "blips" in raw:
        raw = raw["blips"]
    if not isinstance(raw, list):
        raise ValueError("unexpected radar JSON shape")
    out = []
    for b in raw:
        name = (b.get("name") or "").strip()
        if not name:
            continue
        out.append(
            {
                "name": name,
                "ring": (b.get("ring") or "").strip().lower(),
                "quadrant": (b.get("quadrant") or "").strip().lower(),
                "status": (b.get("status") or "").strip().lower(),
                "isNew": str(b.get("isNew", "")).upper() in {"TRUE", "1", "YES"},
                "description": strip_html(b.get("description") or ""),
                "relatedBlips": b.get("relatedBlips") or [],
            }
        )
    out.sort(key=lambda x: (x["quadrant"], x["ring"], x["name"].lower()))
    return out


def strip_html(text: str) -> str:
    text = text.replace('\\"', '"')
    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def index_by_name(blips: list[dict]) -> dict[str, dict]:
    return {b["name"]: b for b in blips}


def diff_blips(prev: list[dict], curr: list[dict]) -> dict:
    p = index_by_name(prev)
    c = index_by_name(curr)
    added = []
    removed = []
    moved = []
    unchanged = []
    for name, cb in c.items():
        if name not in p:
            added.append(cb)
        else:
            pb = p[name]
            if pb["ring"] != cb["ring"] or pb["quadrant"] != cb["quadrant"]:
                moved.append(
                    {
                        "name": name,
                        "from": {"ring": pb["ring"], "quadrant": pb["quadrant"]},
                        "to": {"ring": cb["ring"], "quadrant": cb["quadrant"]},
                        "description": cb["description"][:500],
                    }
                )
            else:
                unchanged.append(name)
    for name, pb in p.items():
        if name not in c:
            removed.append(pb)
    return {
        "added": sorted(added, key=lambda x: x["name"].lower()),
        "removed": sorted(removed, key=lambda x: x["name"].lower()),
        "moved": sorted(moved, key=lambda x: x["name"].lower()),
        "unchanged_count": len(unchanged),
    }


def write_change_report(diff: dict, prev_label: str, curr_label: str, out: Path) -> None:
    lines = [
        f"# Thoughtworks Radar 差分",
        "",
        f"- 比較: `{prev_label}` → `{curr_label}`",
        f"- 生成: {utc_now()}",
        f"- 追加: {len(diff['added'])} / 移動: {len(diff['moved'])} / 削除: {len(diff['removed'])} / 変化なし: {diff['unchanged_count']}",
        "",
        "## 調査キュー（変化した技術）",
        "",
        "号を作るときは、以下を優先してウェブ検索・はてな／日経で補足し、本ニュースの対象に合うものを記事候補にする。",
        "",
    ]
    if diff["added"]:
        lines.append("### 新規 (New)")
        for b in diff["added"]:
            lines.append(
                f"- **{b['name']}** — `{b['quadrant']}` / `{b['ring']}`"
            )
            if b.get("description"):
                lines.append(f"  - {b['description'][:280]}{'…' if len(b['description']) > 280 else ''}")
        lines.append("")
    if diff["moved"]:
        lines.append("### リング／象限の移動 (Moved)")
        for m in diff["moved"]:
            lines.append(
                f"- **{m['name']}** — `{m['from']['quadrant']}/{m['from']['ring']}` → `{m['to']['quadrant']}/{m['to']['ring']}`"
            )
        lines.append("")
    if diff["removed"]:
        lines.append("### 今号から外れた (Removed)")
        for b in diff["removed"]:
            lines.append(f"- **{b['name']}** — 旧 `{b['quadrant']}` / `{b['ring']}`")
        lines.append("")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def content_hash(blips: list[dict]) -> str:
    payload = json.dumps(blips, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--from-file", type=Path, help="ローカル JSON を current として取り込む")
    parser.add_argument(
        "--prev-file",
        type=Path,
        help="差分比較の前回ファイル（省略時は current.json の直前履歴）",
    )
    args = parser.parse_args()

    HISTORY.mkdir(parents=True, exist_ok=True)
    CHANGES_DIR.mkdir(parents=True, exist_ok=True)

    if args.from_file:
        raw = load_json(args.from_file)
        source = str(args.from_file)
    else:
        try:
            url = resolve_latest_json_url()
            raw = json.loads(fetch(url).decode("utf-8"))
            source = url
            print(f"fetched latest: {url}")
        except Exception as e:  # noqa: BLE001
            raise SystemExit(f"failed to fetch radar JSON: {e}") from e

    blips = normalize_blips(raw)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d")
    snap_path = HISTORY / f"snapshot-{stamp}.json"
    save_json(
        snap_path,
        {
            "fetched_at": utc_now(),
            "source": source,
            "official_url": OFFICIAL_URL,
            "blip_count": len(blips),
            "blips": blips,
        },
    )

    prev_blips = None
    prev_label = "none"
    if args.prev_file and args.prev_file.exists():
        prev_raw = load_json(args.prev_file)
        prev_blips = normalize_blips(prev_raw if isinstance(prev_raw, list) else prev_raw.get("blips", prev_raw))
        prev_label = args.prev_file.name
    elif CURRENT.exists():
        prev_raw = load_json(CURRENT)
        prev_blips = normalize_blips(prev_raw.get("blips", prev_raw))
        prev_label = "current.json(previous)"

    package = {
        "fetched_at": utc_now(),
        "source": source,
        "official_url": OFFICIAL_URL,
        "blip_count": len(blips),
        "content_hash": content_hash(blips),
        "blips": blips,
    }

    changed = True
    if CURRENT.exists():
        old = load_json(CURRENT)
        if old.get("content_hash") == package["content_hash"]:
            changed = False

    save_json(CURRENT, package)
    save_json(
        META,
        {
            "updated_at": utc_now(),
            "changed": changed,
            "blip_count": len(blips),
            "content_hash": package["content_hash"],
            "source": source,
            "official_url": OFFICIAL_URL,
            "latest_snapshot": str(snap_path.relative_to(ROOT)),
        },
    )

    if prev_blips is not None:
        d = diff_blips(prev_blips, blips)
        report = CHANGES_DIR / f"diff-{stamp}.md"
        write_change_report(d, prev_label, snap_path.name, report)
        # 常に latest も更新
        write_change_report(d, prev_label, snap_path.name, CHANGES_DIR / "latest.md")
        save_json(
            CHANGES_DIR / "latest.json",
            {
                "compared_at": utc_now(),
                "prev": prev_label,
                "curr": snap_path.name,
                "added": [b["name"] for b in d["added"]],
                "moved": [m["name"] for m in d["moved"]],
                "removed": [b["name"] for b in d["removed"]],
                "counts": {
                    "added": len(d["added"]),
                    "moved": len(d["moved"]),
                    "removed": len(d["removed"]),
                    "unchanged": d["unchanged_count"],
                },
            },
        )
        print(f"diff written: {report.relative_to(ROOT)}")
        print(
            f"added={len(d['added'])} moved={len(d['moved'])} removed={len(d['removed'])} unchanged={d['unchanged_count']}"
        )
    else:
        print("no previous snapshot; baseline saved only")

    # 調査キュー（今号の New / Moved in を優先）
    queue_path = CHANGES_DIR / "investigation-queue.md"
    write_investigation_queue(blips, queue_path)

    print(f"current: {CURRENT.relative_to(ROOT)} ({len(blips)} blips, changed={changed})")
    print(f"investigation queue: {queue_path.relative_to(ROOT)}")
    return 0


def write_investigation_queue(blips: list[dict], out: Path) -> None:
    kw = re.compile(
        r"agent|harness|llm|model|coding|context|mcp|sandbox|skill|prompt|rag|observab|eval",
        re.I,
    )
    news = [b for b in blips if b.get("isNew") or b.get("status") in {"new", "moved in", "movedin"}]
    priority = [b for b in news if kw.search(b["name"] + " " + (b.get("description") or ""))]
    other = [b for b in news if b not in priority]
    lines = [
        "# Thoughtworks Radar 調査キュー",
        "",
        f"- 生成: {utc_now()}",
        f"- 公式: {OFFICIAL_URL}",
        f"- blip総数: {len(blips)} / New系: {len(news)}",
        "",
        "号作成時は、まずこのキューの技術を調べ、本ニュースの対象に合うものを記事候補にする。",
        "",
        "## 優先（エージェント／モデル／ハーネス関連）",
        "",
    ]
    for b in sorted(priority, key=lambda x: (x["ring"], x["name"].lower())):
        lines.append(f"- **{b['name']}** — `{b['quadrant']}` / `{b['ring']}` ({b.get('status') or 'new'})")
        if b.get("description"):
            d = b["description"]
            lines.append(f"  - {d[:220]}{'…' if len(d) > 220 else ''}")
    lines += ["", "## その他の変化", ""]
    for b in sorted(other, key=lambda x: (x["quadrant"], x["ring"], x["name"].lower())):
        lines.append(f"- **{b['name']}** — `{b['quadrant']}` / `{b['ring']}` ({b.get('status') or 'new'})")
    lines.append("")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
