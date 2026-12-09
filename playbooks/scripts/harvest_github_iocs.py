#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
harvest_github_iocs.py — RSI 工具自进化：结构化开源威胁情报仓（ESET / ClickGrab / Unit42 / Web3 钓鱼库）批量拉取器
直接通过 GitHub API / Raw 端点拉取机器可读 IOC 清单，落盘至 corpus/markdown/ 并抽取 SHA-256 送入样本队列。
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

import requests

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "playbooks" / "scripts"))
import fetch_web, fetch_sample  # noqa: E402

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) DeceptionWikiRSI/3.0"}

RAW_FEEDS = [
    ("https://raw.githubusercontent.com/MHaggis/ClickGrab/main/README.md", "ClickFix命令诱导", "ClickGrab README & ClickFix Variant Signatures"),
    ("https://raw.githubusercontent.com/eset/malware-ioc/master/ngate/samples.sha256", "密码框诱导", "ESET malware-ioc NGate NFC Relay SHA256 Feed"),
    ("https://raw.githubusercontent.com/eset/malware-ioc/master/spyloan/samples.sha256", "金融欺诈", "ESET malware-ioc SpyLoan Predatory Loan SHA256 Feed"),
    ("https://raw.githubusercontent.com/eset/malware-ioc/master/fluhorse/samples.sha256", "密码框诱导", "ESET malware-ioc FluHorse Android Phishing SHA256 Feed"),
    ("https://raw.githubusercontent.com/eset/malware-ioc/master/ahmyth/samples.sha256", "高危权限诱导", "ESET malware-ioc AhMyth Android RAT SHA256 Feed"),
    ("https://raw.githubusercontent.com/polkadot-js/phishing/master/address.json", "密码框诱导", "Polkadot-JS Web3 Phishing & Drainer Address Feed"),
]

SHA256_RE = re.compile(r"\b([a-fA-F0-9]{64})\b")


def save_raw_feed(url: str, track: str, title: str, content: str) -> str:
    manifest = fetch_web.load_manifest()
    norm = fetch_web.norm_url(url)
    if norm in manifest.get("sources", {}):
        return "duplicate"
    sid = fetch_web.make_source_id(norm)
    out_dir = ROOT / "corpus" / "markdown" / sid
    out_dir.mkdir(parents=True, exist_ok=True)
    header = f"# {title}\n\n- Source: {url}\n- Track: {track}\n- Fetched: {datetime.now().isoformat()}\n\n---\n\n"
    (out_dir / "source.md").write_text(header + content[:250000], encoding="utf-8")
    manifest.setdefault("sources", {})[norm] = {
        "source_id": sid,
        "url": norm,
        "title": title,
        "track": track,
        "source_type": "github_ioc_feed",
        "backend": "github_raw",
        "chars": len(content),
        "markdown_path": f"corpus/markdown/{sid}/source.md",
        "fetched_at": datetime.now().isoformat(),
    }
    fetch_web.save_manifest(manifest)
    return "ingested"


def main() -> None:
    ingested = 0
    extracted_hashes: list[tuple[str, str]] = []
    for url, track, title in RAW_FEEDS:
        try:
            r = requests.get(url, headers=HEADERS, timeout=25)
            if r.status_code != 200 or not r.text.strip():
                print(f"[GH SKIP {r.status_code}] {url}", flush=True)
                continue
            st = save_raw_feed(url, track, title, r.text)
            if st == "ingested":
                ingested += 1
            hashes = list(dict.fromkeys(h.lower() for h in SHA256_RE.findall(r.text)))
            print(f"[GH {st.upper()}] {title} | chars={len(r.text)} | sha256_count={len(hashes)}", flush=True)
            for h in hashes[:6]:
                extracted_hashes.append((h, track))
        except Exception as e:
            print(f"[GH ERR] {url} -> {e}", flush=True)

    smp_ok = 0
    for h, track in extracted_hashes[:12]:
        try:
            res = fetch_sample.process_sample(h, track_override=track)
            if res.get("status") == "analyzed":
                smp_ok += 1
                print(f"[GH->MB SMP OK] {res.get('family')} | {res.get('package')} | {h[:12]}", flush=True)
        except Exception:
            pass

    print(f"GH_IOC_HARVEST_DONE feeds_ingested={ingested} candidate_hashes={len(extracted_hashes)} smp_analyzed={smp_ok}", flush=True)


if __name__ == "__main__":
    main()
