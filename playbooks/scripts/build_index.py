#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_index.py — 从 wiki/ 真实磁盘文件重建 wiki/index.md 总索引（SCHEMA v4.1 扁平统一架构）。

设计目标：
  - 适配 v4.1 扁平目录规范（已废除独立 samples/ 子目录，`[事件]`、`[APT]`、`[sample]` 同级平铺）；
  - 以磁盘上的真实 [事件] / [APT] / [sample] / [样本] / [总览] *.md 文件为准，杜绝索引与磁盘脱节；
  - 自动统计事件正文中关联引用的同级 [sample] 实测单包档案数；
  - 幂等：同一磁盘状态重复运行输出完全一致。

用法（Windows PowerShell 先设 UTF-8）：
  $env:PYTHONIOENCODING="utf-8"; python playbooks/scripts/build_index.py
  python playbooks/scripts/build_index.py --check   # 只报告差异不写盘
"""
import argparse
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[2]
WIKI = ROOT / "wiki"
INDEX = WIKI / "index.md"

CATEGORIES = [
    ("[高危权限诱导] Permission Inducement", "高危权限诱导 (Permission Inducement)"),
    ("[密码框诱导] Credential Phishing", "密码框诱导 (Credential Phishing)"),
    ("[金融欺诈] Financial Fraud", "金融欺诈 (Financial Fraud)"),
    ("[ClickFix命令诱导] ClickFix Inducement", "ClickFix 命令诱导 (ClickFix Inducement)"),
    ("[APT攻击] APT Campaigns", "APT 攻击孵化池 (APT Campaigns)"),
    ("[其他用户行为诱骗] Other User-Action Deception", "其他用户行为诱骗 (Other User-Action Deception)"),
]
EVENT_RE = re.compile(r"^\[(事件|APT|文献实证)\]")
UNIT_SAMPLE_RE = re.compile(r"^\[sample\]")
SAMPLE_LIST_RE = re.compile(r"^\[样本\]")
MOC_RE = re.compile(r"^\[总览\]")


def rel_link(target: Path) -> str:
    """相对 wiki/index.md 的 URL 编码链接（quote 默认 safe='/')."""
    rel = target.relative_to(WIKI).as_posix()
    return quote(rel)


def display_title(md: Path) -> str:
    """优先取正文 H1，回退文件名（去扩展名）。"""
    try:
        text = md.read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = ""
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return md.stem


def _count_mounted_samples(md: Path) -> int:
    """统计事件正文中直接关联的同级 [sample] 单包档案数（兼容 Markdown 链接与 Obsidian wikilink）。"""
    try:
        text = md.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return 0
    found = set()
    for m in re.findall(r"\]\((?:[^)]*/)?((?:\[sample\]|%5Bsample%5D)[^/)]+\.md)\)", text):
        found.add(unquote(m).removesuffix(".md"))
    for m in re.findall(r"\[\[(?:\./)?(\[sample\][^|\]]+)", text):
        found.add(unquote(m.strip()).removesuffix(".md"))
    return len(found)


def collect():
    data = {}
    mocs = []
    for dirname, label in CATEGORIES:
        d = WIKI / dirname
        if not d.is_dir():
            data[dirname] = (label, [], [], [])
            continue
        events = []
        unit_samples = []
        sample_lists = []
        for md in sorted(d.rglob("*.md")):
            if MOC_RE.match(md.name):
                mocs.append((display_title(md), rel_link(md)))
            elif SAMPLE_LIST_RE.match(md.name):
                sample_lists.append((display_title(md), rel_link(md)))
            elif UNIT_SAMPLE_RE.match(md.name):
                unit_samples.append((display_title(md), rel_link(md)))
            elif EVENT_RE.match(md.name):
                title = display_title(md)
                n_mounted = _count_mounted_samples(md)
                events.append((title, rel_link(md), n_mounted))
        data[dirname] = (label, events, unit_samples, sample_lists)
    return data, mocs


def build(data, mocs) -> str:
    total_events = sum(len(v[1]) for v in data.values())
    total_unit_samples = sum(len(v[2]) for v in data.values())
    total_sample_lists = sum(len(v[3]) for v in data.values())
    grand_cases = total_events + total_unit_samples
    mounted_events = sum(1 for v in data.values() for e in v[1] if e[2])
    total_mounted_samples = sum(e[2] for v in data.values() for e in v[1])

    tz = timezone(timedelta(hours=8))
    today = datetime.now(tz).strftime("%Y-%m-%d")
    out = []
    out.append("# 端侧诱骗攻击情报 Wiki 总索引\n")
    out.append(
        f"> 最后更新：{today} · 规范版本：**v4.1（扁平统一多模态案例格式）** · "
        f"当前共收录 **{grand_cases} 篇**正式案例档案（含 **{total_events} 篇** `[事件]`/`[APT]` 案例 + "
        f"**{total_unit_samples} 篇**扁平合入的 `[sample]` 真实在野单包剖析），外加 **{total_sample_lists} 篇**类级样本比例统计清单与 **{len(mocs)} 篇**专题总览；"
        f"其中 **{mounted_events} 篇**事件直接交叉关联 **{total_mounted_samples} 份**单包静态/动态实证。"
        "本索引用 `playbooks/scripts/build_index.py` 从磁盘真实档案自动重建，保证账实一致。\n"
    )
    out.append("## 核心导航、趋势统计与专题总览")
    trend_dir = WIKI / "[趋势统计] Trend Statistics"
    if trend_dir.is_dir():
        for tf in sorted(trend_dir.glob("*.md")):
            out.append(f"- [{display_title(tf)}](./{rel_link(tf)})")
    ap = WIKI / "[攻击模式与套路] Attack Patterns" / "[攻击模式与套路] Attack Patterns.md"
    if ap.exists():
        out.append(f"- [攻击模式与套路总库（Attack Patterns）](./{rel_link(ap)})")
    comm = WIKI / "[攻击模式与套路] Attack Patterns" / "[综述] 面向评审委员会的真实在野样本手法分布与分层可解决比例实证报告.md"
    if comm.exists():
        out.append(f"- [[综述] 面向评审委员会的真实在野样本手法分布与分层可解决比例实证报告](./{rel_link(comm)})")
    aud_log = WIKI / "样本自查自纠与返工审计记录.md"
    if aud_log.exists():
        out.append(f"- [样本库全量红队自查自纠与返工审计记录](./{rel_link(aud_log)})")
    sm = WIKI / "[情报信源测绘地图] Intelligence Source Map.md"
    if sm.exists():
        out.append(f"- [情报信源测绘地图（Intelligence Source Map）](./{rel_link(sm)})")
    for m_title, m_link in mocs:
        out.append(f"- [{m_title}](./{m_link})")
    log = WIKI / "log.md"
    if log.exists():
        out.append(f"- [演进与测绘日志（Evolution Log）](./{rel_link(log)})")
    out.append("")

    for dirname, label in CATEGORIES:
        _, events, unit_samples, sample_lists = data[dirname]
        cat_cases = len(events) + len(unit_samples)
        out.append(f"## {label}（共 {cat_cases} 篇案例：{len(events)} 篇事件/APT + {len(unit_samples)} 篇真实单包档案）")
        if sample_lists:
            out.append("### 类级单包行为序列统计清单（`[样本]`）")
            for s_title, s_link in sample_lists:
                out.append(f"- [{s_title}](./{s_link})")
            out.append("")
        if events:
            out.append("### 真实攻击事件与定向行动档案（`[事件]` / `[APT]`）")
            for title, link, n_mounted in events:
                suffix = f" · 含 `{n_mounted}` 份关联单包实证" if n_mounted > 0 else ""
                out.append(f"- [{title}](./{link}){suffix}")
            out.append("")
        if unit_samples:
            out.append("### 扁平合入的真实在野单包剖析档案（`[sample]`）")
            for title, link in unit_samples:
                out.append(f"- [{title}](./{link})")
            out.append("")
    ref_dir = WIKI / "[平台安全机制与CVE参考] Platform & CVE Reference"
    if ref_dir.is_dir():
        refs = sorted(ref_dir.glob("*.md"))
        if refs:
            out.append(f"## 平台安全机制、政策与 CVE 参考资料（共 {len(refs)} 篇，不计入攻击案例统计分母）")
            for rf in refs:
                out.append(f"- [{display_title(rf)}](./{rel_link(rf)})")
            out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只报告，不写盘")
    args = ap.parse_args()

    data, mocs = collect()
    new_text = build(data, mocs)
    total_ev = sum(len(v[1]) for v in data.values())
    total_us = sum(len(v[2]) for v in data.values())
    total_sl = sum(len(v[3]) for v in data.values())
    print(f"[build_index] 磁盘总案例: {total_ev + total_us} 篇 (事件/APT: {total_ev}, 扁平单包[sample]: {total_us}, 清单页[样本]: {total_sl}, 总览MOC: {len(mocs)})")
    for dirname, label in CATEGORIES:
        _, evs, us, sl = data[dirname]
        print(f"  {len(evs)+len(us):4d}  {label} (事件/APT={len(evs)}, [sample]={len(us)}, [样本]清单={len(sl)})")

    old = INDEX.read_text(encoding="utf-8") if INDEX.exists() else ""
    if old == new_text:
        print("[build_index] index.md 已是最新，无需改动。")
        return
    if args.check:
        print("[build_index] --check: index.md 与磁盘不一致（需重建）。")
        return
    INDEX.write_text(new_text, encoding="utf-8")
    print(f"[build_index] 已写入 {INDEX}（{len(new_text)} chars）")


if __name__ == "__main__":
    main()
