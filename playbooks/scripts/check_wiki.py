#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MANIFEST = json.loads((ROOT / "corpus" / "manifest.json").read_text(encoding="utf-8"))

missing = []
# manifest 中的 sources 含两类：①仅登记 URL（无 markdown_path）②已落盘全文（有 markdown_path）。
# 仅对已落盘全文的记录校验文件存在性，避免把"已登记待抓取"误报为缺失。
fetched_sources = [s for s in MANIFEST["sources"] if s.get("markdown_path")]
for s in fetched_sources:
    if not (ROOT / s["markdown_path"]).exists():
        missing.append(s["markdown_path"])
    if s.get("note_path") and not (ROOT / s["note_path"]).exists():
        missing.append(s["note_path"])

for sm in MANIFEST["samples"]:
    if sm.get("note_path") and not (ROOT / sm["note_path"]).exists():
        missing.append(sm["note_path"])

track_counts = Counter(s.get("track") for s in MANIFEST["sources"])
sample_counts = Counter(s.get("track") for s in MANIFEST["samples"])
print(f"Total Sources registered:  {len(MANIFEST['sources'])} (full-text fetched: {len(fetched_sources)})")
print(f"  Registered by track:     {dict(track_counts)}")
print(f"Total Samples analyzed:    {len(MANIFEST['samples'])} | By track: {dict(sample_counts)}")
print(f"Missing files: {len(missing)}")
if missing:
    for m in missing[:10]:
        print("  MISSING:", m)
