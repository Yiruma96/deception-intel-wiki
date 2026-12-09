#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
端侧应用诱骗情报 LLM Wiki 每日自动采集与增量入库主程序
支持:
  --initial-sweep : 首轮深度全量拉网（多轮查询 + 更高配额 + 多标签样本下载分析）
  默认模式        : 每日增量检索（自动去重，仅抓取未入库的新报道/博客/报告与新在野样本）
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

import requests

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

import fetch_sample
import fetch_web

ROOT = SCRIPTS_DIR.parent.parent
LOG_MD = ROOT / "wiki" / "log.md"
LOG_DIR = ROOT / "logs"

SEARCH_QUERIES = {
    "金融欺诈": [
        "虚假投资理财 涉诈App 提现 缴税 解冻 案例 逆向 分析",
        "刷单返利 涉诈App 连单 负余额 客服充值 案例分析",
        "虚假网贷 App 银行卡号输错 冻结 解冻金 诈骗 案例",
        "民族资产解冻 扶贫 App 伪造红头文件 保密 诈骗 案例",
        "pig butchering fake trading app android WebView analysis threat report",
        "CryptoRom SpyLoan MoneyMonger fake loan app android reverse engineering",
        "task scam mobile app negative balance lucky order threat report",
        "涉诈App 逆向 分析 微信公众号 金融欺诈 杀猪盘",
    ],
    "高危权限诱导": [
        "Android 无障碍服务 诱导开启 恶意软件 银联会议 远程控屏 分析",
        "Android accessibility service abuse malware social engineering threat report",
        "SecuriDropper Brokewell Anatsa ToxicPanda accessibility bypass restricted settings",
        "macOS stealer fake update Gatekeeper TCC screen recording lure analysis",
        "安卓 木马 诱导开启 无障碍 权限 绕过 受限设置 逆向",
    ],
    "密码框诱导": [
        "Android banking trojan overlay phishing attack credential stealing analysis",
        "假冒银行App 仿冒登录 密码框 钓鱼 劫持验证码 逆向 分析",
        "Android lockscreen PIN pattern phishing accessibility overlay malware",
        "Crocodilus seed phrase phishing overlay crypto wallet android malware",
        "安卓 银行木马 覆盖层 密码钓鱼 窃取凭据 威胁报告",
    ],
}

SAMPLE_TAGS = [
    ("banker", "密码框诱导"),
    ("mamont", "金融欺诈"),
    ("anatsa", "高危权限诱导"),
    ("brokewell", "高危权限诱导"),
    ("godfather", "密码框诱导"),
    ("octo", "高危权限诱导"),
    ("coper", "密码框诱导"),
    ("spyloan", "金融欺诈"),
    ("apk", "金融欺诈"),
]

SKIP_DOMAINS = (
    "youtube.com", "youtu.be", "tiktok.com", "douyin.com", "bilibili.com",
    "zhihu.com/question", "baidu.com/s", "google.com/search", "facebook.com",
    "instagram.com", "x.com", "twitter.com",
)


def tavily_search(query: str, max_results: int = 8) -> list[dict]:
    cfg = fetch_web.load_cfg()
    for key in cfg.get("tavily_keys", []):
        try:
            r = requests.post(
                "https://api.tavily.com/search",
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                json={"query": query, "search_depth": "advanced", "max_results": max_results},
                timeout=30,
            )
            if r.status_code == 200:
                return r.json().get("results", [])
        except Exception:
            continue
    return []


def guess_source_type(url: str) -> str:
    u = url.lower()
    if "mp.weixin.qq.com" in u:
        return "weixin"
    if u.endswith(".pdf") or "ic3.gov" in u or "report" in u:
        return "report"
    if any(k in u for k in ("arxiv.org", "usenix.org", "ieee.org", "acm.org", "ndss")):
        return "paper"
    if any(k in u for k in ("news", "gov.cn", "people.com.cn", "cctv.com", "cpd.com.cn", "thepaper.cn", "chinanews")):
        return "news"
    return "blog"


def append_log(entry_md: str) -> None:
    LOG_MD.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_MD, "a", encoding="utf-8") as f:
        f.write("\n" + entry_md.strip() + "\n")


def run_collection(initial_sweep: bool = False, max_per_query: int = 5, max_new_web: int = 30, max_new_samples: int = 10) -> dict:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    stats = {"started_at": ts, "mode": "initial_sweep" if initial_sweep else "daily_incremental", "web_ingested": [], "web_skipped": 0, "web_failed": 0, "samples_analyzed": [], "samples_skipped": 0}

    manifest = fetch_web.load_manifest()
    seen_urls = {fetch_web.norm_url(s["source_url"]) for s in manifest["sources"]}
    seen_hashes = {s["sha256"] for s in manifest["samples"]}

    # 0. On initial sweep, first ingest curated high-signal seed URLs from sources_catalog.json
    cat_path = ROOT / "playbooks" / "config" / "sources_catalog.json"
    if initial_sweep and cat_path.exists():
        cat = json.loads(cat_path.read_text(encoding="utf-8"))
        for seed in cat.get("curated_seed_urls", []):
            url = fetch_web.norm_url(seed.get("url") or "")
            if not url or url in seen_urls:
                stats["web_skipped"] += 1
                continue
            seen_urls.add(url)
            try:
                res = fetch_web.ingest_url(
                    url=url,
                    track=seed["track"],
                    source_type=seed.get("source_type", "report"),
                    title_hint=seed.get("title", ""),
                )
                if res.get("status") == "ingested":
                    stats["web_ingested"].append(res)
            except Exception:
                stats["web_failed"] += 1

    # 1. Web / Report / Blog / WeChat collection
    for track, queries in SEARCH_QUERIES.items():
        for q in queries:
            if len(stats["web_ingested"]) >= max_new_web:
                break
            results = tavily_search(q, max_results=max_per_query)
            for item in results:
                if len(stats["web_ingested"]) >= max_new_web:
                    break
                url = fetch_web.norm_url(item.get("url") or "")
                if not url or url in seen_urls or any(d in url.lower() for d in SKIP_DOMAINS):
                    stats["web_skipped"] += 1
                    continue
                seen_urls.add(url)
                try:
                    res = fetch_web.ingest_url(
                        url=url,
                        track=track,
                        source_type=guess_source_type(url),
                        title_hint=item.get("title") or "",
                    )
                    if res.get("status") == "ingested":
                        stats["web_ingested"].append(res)
                        # If article contains SHA256 hashes, try downloading from MalwareBazaar!
                        for h in (res.get("iocs", {}).get("sha256") or [])[:2]:
                            if h.lower() not in seen_hashes and len(stats["samples_analyzed"]) < max_new_samples:
                                sres = fetch_sample.process_sample(h.lower(), track_override=track)
                                if sres.get("status") == "analyzed":
                                    seen_hashes.add(h.lower())
                                    stats["samples_analyzed"].append(sres)
                except Exception:
                    stats["web_failed"] += 1

    # 2. MalwareBazaar sample polling & automated static reverse engineering
    for tag, default_track in SAMPLE_TAGS:
        if len(stats["samples_analyzed"]) >= max_new_samples:
            break
        try:
            items = fetch_sample.query_tag(tag, limit=6 if initial_sweep else 3)
        except Exception:
            continue
        for it in items:
            if len(stats["samples_analyzed"]) >= max_new_samples:
                break
            h = (it.get("sha256_hash") or "").lower()
            ftype = (it.get("file_type") or "").lower()
            if not h or h in seen_hashes or ftype not in ("apk", "macho", "dmg"):
                stats["samples_skipped"] += 1
                continue
            try:
                sres = fetch_sample.process_sample(h, meta=it, track_override=default_track if tag != "apk" else "")
                if sres.get("status") == "analyzed":
                    seen_hashes.add(h)
                    stats["samples_analyzed"].append(sres)
            except Exception:
                continue

    # 3. Write run log
    run_log_path = LOG_DIR / f"run_{ts}.json"
    run_log_path.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")

    md_log = (
        f"### {datetime.now().strftime('%Y-%m-%d %H:%M')} · 自动采集（{stats['mode']}）\n"
        f"- 新增落盘网页/报告/博客：**{len(stats['web_ingested'])}** 篇（跳过重复 {stats['web_skipped']}，抓取失败 {stats['web_failed']}）\n"
        f"- 新增下载并静态剖析样本：**{len(stats['samples_analyzed'])}** 份\n"
        f"- 详细运行日志：`logs/run_{ts}.json`\n"
    )
    append_log(md_log)
    print(json.dumps({"mode": stats["mode"], "web_new": len(stats["web_ingested"]), "samples_new": len(stats["samples_analyzed"]), "web_failed": stats["web_failed"]}, ensure_ascii=False))
    return stats


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--initial-sweep", action="store_true")
    ap.add_argument("--max-web", type=int, default=18)
    ap.add_argument("--max-samples", type=int, default=8)
    args = ap.parse_args()
    if args.initial_sweep:
        run_collection(initial_sweep=True, max_per_query=6, max_new_web=args.max_web, max_new_samples=args.max_samples)
    else:
        run_collection(initial_sweep=False, max_per_query=4, max_new_web=args.max_web, max_new_samples=args.max_samples)


if __name__ == "__main__":
    main()
