#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
frontier_ctl.py — 端侧诱骗情报 RSI 测绘前沿队列管理器
维护 corpus/frontier.json，支持查看高优待测绘种子、新增二阶裂变线索、更新探测状态与收益评分。
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FRONTIER_PATH = ROOT / "corpus" / "frontier.json"


def load_frontier() -> dict:
    if not FRONTIER_PATH.exists():
        return {
            "version": "3.0-rsi",
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "seed_entities": [],
            "bulk_feeds": [],
            "blindspots_and_hypotheses": [],
            "dead_ends_and_bypasses": [],
        }
    return json.loads(FRONTIER_PATH.read_text(encoding="utf-8"))


def save_frontier(data: dict) -> None:
    data["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    FRONTIER_PATH.parent.mkdir(parents=True, exist_ok=True)
    FRONTIER_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def cmd_stats(args: argparse.Namespace) -> None:
    data = load_frontier()
    for section in ("seed_entities", "bulk_feeds", "blindspots_and_hypotheses"):
        items = data.get(section, [])
        by_status: dict[str, int] = {}
        for it in items:
            st = it.get("status", "unexplored")
            by_status[st] = by_status.get(st, 0) + 1
        print(f"[{section}] total={len(items)} | status={by_status}")
    print(f"[dead_ends_and_bypasses] total={len(data.get('dead_ends_and_bypasses', []))}")


def cmd_next(args: argparse.Namespace) -> None:
    data = load_frontier()
    candidates = []
    for section in ("bulk_feeds", "seed_entities", "blindspots_and_hypotheses"):
        for it in data.get(section, []):
            if it.get("status", "unexplored") in ("unexplored", "partial"):
                candidates.append((it.get("priority", 50), section, it))
    candidates.sort(key=lambda x: x[0], reverse=True)
    for prio, sec, it in candidates[: args.limit]:
        print(f"[P{prio}] ({sec}) id={it['id']} | track={it.get('track','-')} | {it['title']} -> {it.get('next_action','')}")


def cmd_add(args: argparse.Namespace) -> None:
    data = load_frontier()
    sec = args.section
    existing_ids = {it["id"] for it in data.get(sec, [])}
    if args.id in existing_ids:
        print(f"SKIP duplicate id={args.id}")
        return
    entry = {
        "id": args.id,
        "title": args.title,
        "track": args.track,
        "priority": args.priority,
        "status": "unexplored",
        "discovered_from": args.source,
        "next_action": args.action,
        "created_at": datetime.now().strftime("%Y-%m-%d"),
    }
    data.setdefault(sec, []).append(entry)
    save_frontier(data)
    print(f"ADDED {args.id} to {sec}")


def cmd_mark(args: argparse.Namespace) -> None:
    data = load_frontier()
    found = False
    for sec in ("seed_entities", "bulk_feeds", "blindspots_and_hypotheses"):
        for it in data.get(sec, []):
            if it["id"] == args.id:
                it["status"] = args.status
                if args.notes:
                    it["notes"] = args.notes
                if args.cursor:
                    it["last_cursor"] = args.cursor
                it["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
                found = True
    if found:
        save_frontier(data)
        print(f"UPDATED {args.id} -> {args.status}")
    else:
        print(f"NOT FOUND {args.id}")


def main() -> None:
    ap = argparse.ArgumentParser(description="RSI Frontier Queue Controller")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("stats")
    p_next = sub.add_parser("next")
    p_next.add_argument("--limit", type=int, default=10)

    p_add = sub.add_parser("add")
    p_add.add_argument("--section", choices=["seed_entities", "bulk_feeds", "blindspots_and_hypotheses"], default="seed_entities")
    p_add.add_argument("--id", required=True)
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--track", required=True)
    p_add.add_argument("--priority", type=int, default=80)
    p_add.add_argument("--source", default="")
    p_add.add_argument("--action", required=True)

    p_mark = sub.add_parser("mark")
    p_mark.add_argument("--id", required=True)
    p_mark.add_argument("--status", choices=["unexplored", "partial", "ingested", "exhausted", "dead_end"], required=True)
    p_mark.add_argument("--notes", default="")
    p_mark.add_argument("--cursor", default="")

    args = ap.parse_args()
    {"stats": cmd_stats, "next": cmd_next, "add": cmd_add, "mark": cmd_mark}[args.cmd](args)


if __name__ == "__main__":
    main()
