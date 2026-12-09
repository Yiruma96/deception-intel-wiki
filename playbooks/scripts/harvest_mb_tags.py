#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
harvest_mb_tags.py — RSI 工具自进化 v3：MalwareBazaar 44 家族标签 + file_type=apk 实时流批量拉取与静态逆向
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "playbooks" / "scripts"))
import fetch_sample  # noqa: E402

TAG_TO_TRACK = [
    ("Vultur", "高危权限诱导"),
    ("NGate", "密码框诱导"),
    ("Anatsa", "高危权限诱导"),
    ("SpyNote", "高危权限诱导"),
    ("Xenomorph", "高危权限诱导"),
    ("SharkBot", "高危权限诱导"),
    ("Hydra", "高危权限诱导"),
    ("CraxsRAT", "高危权限诱导"),
    ("Brokewell", "高危权限诱导"),
    ("Octo", "高危权限诱导"),
    ("Medusa", "高危权限诱导"),
    ("Chameleon", "高危权限诱导"),
    ("GoldDigger", "高危权限诱导"),
    ("DogeRAT", "高危权限诱导"),
    ("AhMyth", "高危权限诱导"),
    ("Mandrake", "高危权限诱导"),
    ("Alien", "高危权限诱导"),
    ("Cabassous", "高危权限诱导"),
    ("FluBot", "高危权限诱导"),
    ("Teabot", "高危权限诱导"),
    ("Anubis", "高危权限诱导"),
    ("Coper", "密码框诱导"),
    ("Ermac", "密码框诱导"),
    ("Cerberus", "密码框诱导"),
    ("Hook", "密码框诱导"),
    ("GodFather", "密码框诱导"),
    ("BTMob", "密码框诱导"),
    ("Sova", "密码框诱导"),
    ("Nexus", "密码框诱导"),
    ("Ginp", "密码框诱导"),
    ("Gustuff", "密码框诱导"),
    ("BankBot", "密码框诱导"),
    ("Faketoken", "密码框诱导"),
    ("Marcher", "密码框诱导"),
    ("FluHorse", "密码框诱导"),
    ("sms-stealer", "密码框诱导"),
    ("banker", "密码框诱导"),
    ("Mamont", "金融欺诈"),
    ("SpyLoan", "金融欺诈"),
    ("Joker", "金融欺诈"),
    ("Harly", "金融欺诈"),
    ("AMOS", "ClickFix命令诱导"),
    ("Poseidon", "ClickFix命令诱导"),
    ("BeaverTail", "ClickFix命令诱导"),
]

TARGET_EXTS = {"apk", "dmg", "macho", "pkg"}


def run_harvest(per_tag: int = 2, max_total: int = 28, include_apk_stream: bool = True) -> dict:
    manifest = fetch_sample.load_manifest()
    samples_raw = manifest.get("samples", [])
    seen_hashes = {s.get("sha256", "").lower() for s in samples_raw} if isinstance(samples_raw, list) else set(samples_raw.keys())
    stats = {"queried_tags": 0, "candidates": 0, "analyzed": 0, "skipped": 0, "errors": 0, "by_tag": {}}

    if include_apk_stream:
        try:
            resp = fetch_sample.mb_post({"query": "get_file_type", "file_type": "apk", "limit": 20}).json()
            for row in resp.get("data", [])[:8]:
                if stats["analyzed"] >= max_total:
                    break
                sha256 = (row.get("sha256_hash") or "").lower()
                if not sha256 or sha256 in seen_hashes:
                    continue
                res = fetch_sample.process_sample(sha256, track_override="高危权限诱导")
                if res.get("status") == "analyzed":
                    seen_hashes.add(sha256)
                    stats["analyzed"] += 1
                    stats["by_tag"]["apk_live_stream"] = stats["by_tag"].get("apk_live_stream", 0) + 1
                    print(f"[MB STREAM OK {stats['analyzed']:02d}] {row.get('file_name')} | {res.get('package')} | {sha256[:12]}", flush=True)
        except Exception as e:
            print(f"[MB STREAM ERR] {e}", flush=True)

    for tag, track in TAG_TO_TRACK:
        if stats["analyzed"] >= max_total:
            break
        stats["queried_tags"] += 1
        try:
            rows = fetch_sample.query_tag(tag, limit=35)
        except Exception as e:
            print(f"[TAG ERR] {tag}: {e}", flush=True)
            stats["errors"] += 1
            continue

        picked = 0
        for row in rows:
            if picked >= per_tag or stats["analyzed"] >= max_total:
                break
            sha256 = (row.get("sha256_hash") or "").lower()
            ftype = (row.get("file_type") or "").lower()
            fname = (row.get("file_name") or "").lower()
            if not sha256 or sha256 in seen_hashes:
                continue
            if ftype not in TARGET_EXTS and not fname.endswith((".apk", ".dmg", ".pkg")):
                continue
            stats["candidates"] += 1
            try:
                res = fetch_sample.process_sample(sha256, track_override=track)
                if res.get("status") == "analyzed":
                    seen_hashes.add(sha256)
                    picked += 1
                    stats["analyzed"] += 1
                    stats["by_tag"][tag] = stats["by_tag"].get(tag, 0) + 1
                    print(f"[MB TAG OK {stats['analyzed']:02d}] tag={tag} | {res.get('family')} | {res.get('package')} | {sha256[:12]}", flush=True)
                else:
                    stats["skipped"] += 1
            except Exception as e:
                stats["errors"] += 1
                print(f"[MB SMP ERR] tag={tag} {sha256[:12]} -> {e}", flush=True)

    print(f"MB_TAG_HARVEST_DONE {json.dumps(stats, ensure_ascii=False)}", flush=True)
    return stats


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-tag", type=int, default=2)
    ap.add_argument("--max-total", type=int, default=28)
    args = ap.parse_args()
    run_harvest(per_tag=args.per_tag, max_total=args.max_total)
