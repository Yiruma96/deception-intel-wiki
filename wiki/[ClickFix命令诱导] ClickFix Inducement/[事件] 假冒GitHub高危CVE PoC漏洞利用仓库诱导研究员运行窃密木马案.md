---
title: "[事件] 假冒GitHub高危CVE PoC漏洞利用仓库诱导研究员运行窃密木马案"
category: "ClickFix命令诱导"
hop: "Hop 30B"
active_period: "2024–2025"
region: "全球安全研究员与开发工程师"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 30B"
---

# [事件] 假冒GitHub高危CVE PoC漏洞利用仓库诱导研究员运行窃密木马案

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2024–2025 ｜ **主要波及地区**：全球安全研究员与开发工程师 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：假 PoC 窃密投毒团伙

## 一、事件核心摘要

Hive Pro 与 Trend Micro（2025-03）披露攻击者紧跟热点高危 CVE（如 `CVE-2024-49113 LDAPNightmare`），利用生成式 AI 批量生成专业 README 伪造 GitHub PoC 仓库，诱使研究员下载运行 `poc.exe` 或 `Release.zip`（含 `luajit.exe`/`Launcher.bat`）落地 Smart Loader 与 Lumma Stealer。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 蹭热点 CVE + AI 润色文档：第一时间创建高危漏洞 PoC 仓库并用 AI 撰写逼真复现说明刷高星标。
- 2. 诱导运行一键复现程序：吸引安全研究员与运维人员下载 `poc.exe` 或 `Release.zip`。
- 3. 合法解释器侧载加载器：通过 `Launcher.bat` 与 `luajit.exe` 侧载混淆脚本部署 Smart Loader。
- 4. 窃取研究员凭据外传：释放 Lumma Stealer 采集系统敏感数据、钱包与凭据发往远程 FTP/C2。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 仿冒漏洞：`CVE-2024-49113 (LDAPNightmare)`；典型载荷：`poc.exe`、`luajit.exe` + `Launcher.bat`。

## 四、一手权威报告逐字原话

> Cybercriminals are spreading infostealer malware disguised as a PoC exploit for the CVE-2024-49113 (aka LDAPNightmare) vulnerability via fake GitHub repositories.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 对刚克隆/下载的 GitHub 仓库中直接包含预编译 `.exe`/`.bat` 且外连陌生 FTP/IP 触发高危拦截。

## 六、一手权威信源

- [Fake LDAPNightmare Exploit on GitHub Spreads Infostealer Malware - Hive Pro](https://hivepro.com/threat-advisory/fake-ldapnightmare-exploit-on-github-spreads-infostealer-malware)
- [AI-Assisted Fake GitHub Repositories Campaign - Trend Micro (2025)](https://www.trendmicro.com/ja_jp/research/25/c/ai-assisted-fake-github-repositories.html)
