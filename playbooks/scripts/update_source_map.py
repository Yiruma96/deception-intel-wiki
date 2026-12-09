#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent.parent
MANIFEST = json.loads((ROOT / "corpus" / "manifest.json").read_text(encoding="utf-8"))
MAP_PATH = ROOT / "wiki" / "[情报信源测绘地图] Intelligence Source Map.md"

dom_counter = Counter()
dom_tracks = {}
for s in MANIFEST["sources"]:
    u = s.get("source_url") or s.get("url") or ""
    host = "local_seed" if u.startswith("local://") else (urlparse(u).netloc.lower() or "unknown")
    dom_counter[host] += 1
    tr = s.get("track") or s.get("hop") or "多跳测绘"
    dom_tracks.setdefault(host, set()).add(str(tr))

lines = [
    "<!-- AUTO_STATS_START -->",
    f"## 七、全网信源实测命中统计（自动更新于 {datetime.now().strftime('%Y-%m-%d %H:%M')}）",
    f"- 当前全库一手资料总计：**{len(MANIFEST['sources'])}** 篇 | 在野样本独立剖析报告：**{len(MANIFEST['samples'])}** 份 | 已覆盖独立信源域名：**{len(dom_counter)}** 个",
    "",
    "| 信源域名 / 来源 | 已落盘篇数 | 覆盖赛道 / 批次 |",
    "| :--- | :---: | :--- |",
]
for host, cnt in dom_counter.most_common(40):
    tracks_list = sorted(x for x in dom_tracks[host] if x)
    if len(tracks_list) > 6:
        tracks_s = "、".join(tracks_list[:5]) + f" 等({len(tracks_list)}项)"
    else:
        tracks_s = "、".join(tracks_list)
    lines.append(f"| `{host}` | {cnt} | {tracks_s} |")
lines.append("<!-- AUTO_STATS_END -->")
block = "\n".join(lines)

txt = MAP_PATH.read_text(encoding="utf-8")
start_tag = "<!-- AUTO_STATS_START -->"
end_tag = "<!-- AUTO_STATS_END -->"
if start_tag in txt and end_tag in txt:
    pre = txt[:txt.index(start_tag)]
    post = txt[txt.index(end_tag) + len(end_tag):]
    MAP_PATH.write_text(pre + block + post, encoding="utf-8")
print(f"Updated Intelligence Source Map stats: {len(dom_counter)} unique domains, {len(MANIFEST['sources'])} sources, {len(MANIFEST['samples'])} samples.")
