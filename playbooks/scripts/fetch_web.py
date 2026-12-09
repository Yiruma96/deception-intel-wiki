#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
多后端网页/微信公众号/PDF报告全文抓取与去重入库脚本
优先级: Firecrawl (7 key轮换) -> Tavily Extract (5 key轮换) -> Jina Reader -> Requests/BS4 (PDF走PyMuPDF)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent.parent
CFG_PATH = ROOT / "playbooks" / "config" / "api_keys.json"
MANIFEST_PATH = ROOT / "corpus" / "manifest.json"
MD_DIR = ROOT / "corpus" / "markdown"
ORIG_DIR = ROOT / "corpus" / "originals"

TRACK_DIRS = {
    "金融欺诈": ROOT / "wiki" / "[金融欺诈] Financial Fraud",
    "高危权限诱导": ROOT / "wiki" / "[高危权限诱导] Permission Inducement",
    "密码框诱导": ROOT / "wiki" / "[密码框诱导] Credential Phishing",
    "ClickFix命令诱导": ROOT / "wiki" / "[ClickFix命令诱导] ClickFix Inducement",
}


def load_cfg() -> dict:
    return json.loads(CFG_PATH.read_text(encoding="utf-8"))


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def save_manifest(m: dict) -> None:
    MANIFEST_PATH.write_text(json.dumps(m, ensure_ascii=False, indent=2), encoding="utf-8")


def norm_url(url: str) -> str:
    url = url.strip()
    if url.endswith("/") and len(url) > 10:
        url = url[:-1]
    return url


def make_source_id(url: str) -> str:
    h = hashlib.sha1(norm_url(url).encode("utf-8")).hexdigest()[:10]
    host = re.sub(r"[^a-zA-Z0-9]+", "-", urlparse(url).netloc.lower()).strip("-")[:24]
    return f"{host}-{h}"


def safe_filename(title: str, max_len: int = 64) -> str:
    s = re.sub(r'[\\/:*?"<>|\r\n\t]+', " ", title).strip()
    s = re.sub(r"\s+", " ", s)
    return s[:max_len].strip() or "untitled"


def fetch_pdf(url: str, source_id: str) -> tuple[str, str, str]:
    import pymupdf
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
    r.raise_for_status()
    out_dir = ORIG_DIR / source_id
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = out_dir / "original.pdf"
    pdf_path.write_bytes(r.content)
    doc = pymupdf.open(str(pdf_path))
    pages = []
    for i, page in enumerate(doc, 1):
        pages.append(f"## Page {i}\n\n{page.get_text('text')}")
    title = doc.metadata.get("title") or source_id
    doc.close()
    return title, "\n\n".join(pages), "pymupdf"


def fetch_markdown(url: str, cfg: dict, source_id: str) -> tuple[str, str, str]:
    if url.lower().split("?")[0].endswith(".pdf"):
        return fetch_pdf(url, source_id)

    # 1. Firecrawl v2/scrape
    for key in cfg.get("firecrawl_keys", []):
        try:
            resp = requests.post(
                "https://api.firecrawl.dev/v2/scrape",
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                json={"url": url, "formats": ["markdown"]},
                timeout=35,
            )
            if resp.status_code == 200:
                data = resp.json().get("data", {})
                md = (data.get("markdown") or "").strip()
                title = (data.get("metadata", {}).get("title") or "").strip()
                if len(md) >= 200:
                    return title, md, "firecrawl"
        except Exception:
            continue

    # 2. Tavily Extract
    for key in cfg.get("tavily_keys", []):
        try:
            resp = requests.post(
                "https://api.tavily.com/extract",
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                json={"urls": url, "extract_depth": "advanced", "format": "markdown"},
                timeout=35,
            )
            if resp.status_code == 200:
                results = resp.json().get("results", [])
                if results:
                    md = (results[0].get("raw_content") or "").strip()
                    if len(md) >= 200:
                        return "", md, "tavily_extract"
        except Exception:
            continue

    # 3. Jina Reader
    try:
        resp = requests.get(f"https://r.jina.ai/{url}", headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        if resp.status_code == 200 and len(resp.text.strip()) >= 200:
            txt = resp.text.strip()
            m_title = re.search(r"^Title:\s*(.+)$", txt, re.M)
            return (m_title.group(1).strip() if m_title else ""), txt, "jina"
    except Exception:
        pass

    # 4. Direct HTTP + BS4 fallback
    resp = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=25)
    resp.raise_for_status()
    resp.encoding = resp.apparent_encoding or "utf-8"
    soup = BeautifulSoup(resp.text, "lxml")
    title = soup.title.string.strip() if soup.title and soup.title.string else ""
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    text = re.sub(r"\n{3,}", "\n\n", soup.get_text("\n", strip=True))
    return title, text, "requests_bs4"


def extract_iocs(text: str) -> dict:
    sha256s = sorted(set(re.findall(r"\b[a-fA-F0-9]{64}\b", text)))[:20]
    pkgs = sorted(set(re.findall(r"\b(?:com|cn|org|net|io|top|xyz|app)\.[a-zA-Z0-9_]+\.[a-zA-Z0-9_.]+\b", text)))
    pkgs = [p for p in pkgs if not any(p.endswith(ext) for ext in (".com", ".cn", ".org", ".net", ".html", ".php", ".js", ".png", ".jpg", ".css"))][:20]
    trc20 = sorted(set(re.findall(r"\bT[1-9A-HJ-NP-Za-km-z]{33}\b", text)))[:10]
    return {"sha256": sha256s, "packages": pkgs, "trc20": trc20}


def ingest_url(url: str, track: str, source_type: str = "report", title_hint: str = "", force: bool = False) -> dict:
    url_n = norm_url(url)
    manifest = load_manifest()
    for item in manifest["sources"]:
        if norm_url(item["source_url"]) == url_n and not force:
            return {"status": "duplicate", "source_id": item["source_id"], "note_path": item["note_path"]}

    cfg = load_cfg()
    sid = make_source_id(url_n)
    fetched_title, md, backend = fetch_markdown(url_n, cfg, sid)
    title = title_hint.strip() or fetched_title or sid

    md_folder = MD_DIR / sid
    md_folder.mkdir(parents=True, exist_ok=True)
    md_path = md_folder / "source.md"
    header = f"---\nsource_id: {sid}\nsource_url: {url_n}\ntrack: {track}\nsource_type: {source_type}\nfetched_via: {backend}\nfetched_at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n---\n\n# {title}\n\n"
    md_path.write_text(header + md, encoding="utf-8")

    iocs = extract_iocs(md)
    excerpt = "\n".join([ln.strip() for ln in md.splitlines() if ln.strip() and not ln.strip().startswith("![")][:18])[:1600]

    track_dir = ROOT / "corpus" / "raw_notes_archive"
    track_dir.mkdir(parents=True, exist_ok=True)
    prefix = {"report": "report", "blog": "blog", "news": "case", "weixin": "weixin", "paper": "paper"}.get(source_type, "source")
    note_name = f"[{prefix}] {safe_filename(title)}.md"
    note_path = track_dir / note_name
    rel_md = f"../../corpus/markdown/{sid}/source.md"

    ioc_lines = []
    if iocs["packages"]:
        ioc_lines.append(f"- **提及包名/应用标识**：`{'`, `'.join(iocs['packages'][:10])}`")
    if iocs["sha256"]:
        ioc_lines.append(f"- **提及样本 SHA256**：`{'`, `'.join(iocs['sha256'][:8])}`")
    if iocs["trc20"]:
        ioc_lines.append(f"- **提及 TRC-20 地址**：`{'`, `'.join(iocs['trc20'][:5])}`")
    ioc_block = "\n".join(ioc_lines) if ioc_lines else "- 暂未从正文自动提取到明确包名或 SHA256，待人工/二次检索补充。"

    note_body = f"""---
source_id: {sid}
title: "{title.replace('"', "'")}"
track: {track}
source_type: {source_type}
source_url: {url_n}
fetched_via: {backend}
ingested_at: {datetime.now().strftime('%Y-%m-%d')}
status: raw_ingested
---

# {title}

- **所属赛道**：[[{track_dir.name}]]
- **原始链接**：[{url_n}]({url_n})
- **全文落盘**：[corpus/markdown/{sid}/source.md]({rel_md})（抓取引擎：`{backend}`，正文约 `{len(md)}` 字符）

## 一、涉事软件与 IOC 自动抽取线索
{ioc_block}

## 二、原文核心摘录（自动截取前段，供模式抽象与精读）
> {excerpt.replace(chr(10), chr(10) + '> ')}

## 三、端侧诱骗双维模式标注（待迭代精炼）
- **文字诱导话术槽位**：待归类至 [[攻击模式与套路]]
- **端侧 UTG 行为序列**：待归类至 [[攻击模式与套路]]
- **关联样本分析报告**：若上述包名/SHA256 在 MalwareBazaar 或公开库命中，将由 `fetch_sample.py` 下载并互链至 `[样本逆向报告] Sample Analysis/`。
"""
    note_path.write_text(note_body, encoding="utf-8")

    entry = {
        "source_id": sid,
        "title": title,
        "track": track,
        "source_type": source_type,
        "source_url": url_n,
        "fetched_via": backend,
        "markdown_path": str(md_path.relative_to(ROOT)).replace("\\", "/"),
        "note_path": str(note_path.relative_to(ROOT)).replace("\\", "/"),
        "char_count": len(md),
        "iocs": iocs,
        "ingested_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    manifest["sources"] = [s for s in manifest["sources"] if s["source_id"] != sid]
    manifest["sources"].append(entry)
    save_manifest(manifest)
    return {"status": "ingested", "source_id": sid, "backend": backend, "chars": len(md), "note_path": entry["note_path"], "iocs": iocs}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", required=True)
    ap.add_argument("--track", required=True, choices=["金融欺诈", "高危权限诱导", "密码框诱导"])
    ap.add_argument("--source-type", default="report")
    ap.add_argument("--title", default="")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    res = ingest_url(args.url, args.track, args.source_type, args.title, args.force)
    print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
