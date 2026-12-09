#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
run_rsi_cycle.py — 串联执行单轮多源落盘 + GitHub 结构化 IOC 拉取 + MalwareBazaar 24 家族标签真实 APK 批量拉取
"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = Path(r"C:\my_huawei\端安全检测智能体\诱骗类调研wiki")


def run_step(name: str, cmd: list[str]) -> None:
    print(f"\n=== [RSI STEP START] {name} ===", flush=True)
    p = subprocess.run(cmd, cwd=str(ROOT), text=True, encoding="utf-8", errors="replace")
    print(f"=== [RSI STEP END] {name} exit={p.returncode} ===", flush=True)


if __name__ == "__main__":
    py = sys.executable
    run_step("1. GitHub Structured IOC Feeds", [py, "playbooks/scripts/harvest_github_iocs.py"])
    run_step("2. MalwareBazaar 24-Tag Live Sample Harvester", [py, "playbooks/scripts/harvest_mb_tags.py", "--per-tag", "2", "--max-total", "26"])
    run_step("3. Wave 6 Multi-Hop Vetted Web & Hash Queue", [py, "playbooks/scripts/ingest_vetted_batch.py", "vetted_queue_wave6.json"])
    run_step("4. Update Source Map & Check Wiki", [py, "playbooks/scripts/update_source_map.py"])
    run_step("5. Verify Integrity", [py, "playbooks/scripts/check_wiki.py"])
