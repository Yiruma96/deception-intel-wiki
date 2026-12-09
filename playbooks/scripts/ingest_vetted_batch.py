#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki\playbooks\scripts")
import fetch_web, fetch_sample

ROOT = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")
queue_name = sys.argv[1] if len(sys.argv) > 1 else "vetted_queue_wave5.json"
q_path = Path(queue_name) if Path(queue_name).is_absolute() else (ROOT / "playbooks" / "config" / queue_name)
q = json.loads(q_path.read_text(encoding="utf-8"))

web_ok, web_dup, web_err = 0, 0, 0
for url, track, stype, title in q.get("urls", []):
    try:
        r = fetch_web.ingest_url(url, track, stype, title)
        if r.get("status") == "ingested":
            web_ok += 1
            print(f"[WEB OK {web_ok:02d}] {track} | {r['backend']} | {r['chars']}c | {title[:48]}", flush=True)
        else:
            web_dup += 1
    except Exception as e:
        web_err += 1
        print(f"[WEB ERR] {url[:65]} -> {e}", flush=True)

smp_ok, smp_dup, smp_nf = 0, 0, 0
for h, track in q.get("hashes", []):
    try:
        r = fetch_sample.process_sample(h, track_override=track)
        st = r.get("status")
        if st == "analyzed":
            smp_ok += 1
            print(f"[SMP OK {smp_ok:02d}] {r['family']} | {r['package']} | {r['track']} | {h[:12]}", flush=True)
        elif st == "duplicate":
            smp_dup += 1
        else:
            smp_nf += 1
            print(f"[SMP {st}] {h[:12]}", flush=True)
    except Exception as e:
        smp_nf += 1
        print(f"[SMP ERR] {h[:12]} -> {e}", flush=True)

print(f"VETTED_INGEST_DONE queue={q_path.name} web_ok={web_ok} web_dup={web_dup} web_err={web_err} smp_ok={smp_ok} smp_dup={smp_dup} smp_nf={smp_nf}", flush=True)
