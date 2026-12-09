import json, sys
from pathlib import Path
sys.path.insert(0, r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki\playbooks\scripts")
import fetch_web, fetch_sample

ROOT = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")
cat = json.loads((ROOT / "playbooks" / "config" / "sources_catalog.json").read_text(encoding="utf-8"))

# 1. Ingest all un-ingested curated_seed_urls (the 9 new 2025-2026 ThreatFabric/Cleafy/ESET/ICBC reports + any missed earlier)
ingested, skipped, failed = 0, 0, 0
for seed in cat.get("curated_seed_urls", []):
    try:
        res = fetch_web.ingest_url(seed["url"], seed["track"], seed.get("source_type", "report"), seed.get("title", ""))
        if res.get("status") == "ingested":
            ingested += 1
            print(f"[WEB OK] {seed['track']} | {res['backend']} | {res['chars']} chars | {seed['title'][:50]}", flush=True)
        else:
            skipped += 1
    except Exception as e:
        failed += 1
        print(f"[WEB ERR] {seed['url']} -> {e}", flush=True)

# 2. Download & statically analyze diverse families from MalwareBazaar (Android + macOS)
extra_tags = [
    ("brokewell", "高危权限诱导"),
    ("godfather", "密码框诱导"),
    ("octo", "高危权限诱导"),
    ("coper", "密码框诱导"),
    ("spyloan", "金融欺诈"),
    ("ermac", "密码框诱导"),
    ("hook", "高危权限诱导"),
    ("hydra", "高危权限诱导"),
    ("cerberus", "密码框诱导"),
    ("medusa", "高危权限诱导"),
    ("AMOS", "高危权限诱导"),
    ("Poseidon", "高危权限诱导"),
]
m = fetch_sample.load_manifest()
seen_h = {s["sha256"] for s in m["samples"]}
new_samples = 0
for tag, trk in extra_tags:
    if new_samples >= 12:
        break
    try:
        items = fetch_sample.query_tag(tag, limit=3)
    except Exception:
        continue
    for it in items:
        if new_samples >= 12:
            break
        h = (it.get("sha256_hash") or "").lower()
        ft = (it.get("file_type") or "").lower()
        if not h or h in seen_h or ft not in ("apk", "macho", "dmg", "zip"):
            continue
        try:
            r = fetch_sample.process_sample(h, meta=it, track_override=trk)
            if r.get("status") == "analyzed":
                seen_h.add(h)
                new_samples += 1
                print(f"[SAMPLE OK] {tag} | {r['family']} | {r['package']} | {r['track']}", flush=True)
        except Exception as e:
            print(f"[SAMPLE ERR] {h[:12]} -> {e}", flush=True)

print(f"WAVE2_DONE web_ingested={ingested} web_skipped={skipped} web_failed={failed} samples_new={new_samples}", flush=True)
