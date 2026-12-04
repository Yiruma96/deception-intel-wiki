---
title: "[事件] Zloader 假更新与远控会话复活及自定义DNS隧道C2加载器"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2023年底 – 2025-09"
region: "欧美企业终端环境"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [事件] Zloader 假更新与远控会话复活及自定义DNS隧道C2加载器

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2023年底 – 2025-09 ｜ **主要波及地区**：欧美企业终端环境 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：Zloader（Zeus 谱系，关联勒索软件初始访问）

## 一、事件核心摘要

Zscaler ThreatLabz 于 2024 年 12 月至 2025 年 9 月持续追踪沉寂两年后复活的 Zloader（2.9.4.0 及后续迭代版）：通过诱导开启 AnyDesk/Quick Assist 远控或假软件更新落地，引入交互式 Shell 与自定义加密 Base32 DNS 隧道 C2，进而投递 GhostSocks 代理与勒索软件。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 远控社工/假更新投递：诱导受害者启动 AnyDesk/Microsoft Quick Assist 协助会话或点击假更新链接落地。
- 2. 强化反分析与动态解配置：执行环境校验、XOR 静态配置解密与动态 API 解析规避杀软。
- 3. 自定义 DNS 隧道 C2：在 HTTPS 之外启用自定义加密+Base32 编码 DNS 隧道维持高韧性隐蔽通信。
- 4. 交互控机与勒索投递：经交互式 Shell 执行任意载荷，部署 GhostSocks 代理或移交勒索团伙。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 样本 SHA-256：`86ffd411b42d8d06bdb294f48e79393adeea586c56c5c75c1a68ce6315932881`、`01fc5c5fd03b793437ed707233d067b330fb68a2de87e9d8607c6b75caca6356`；C2 示例：`adsemail.com`、`dt1.automotosport.net`。

## 四、一手权威报告逐字原话

> ThreatLabz has identified a new version of Zloader (2.9.4.0) that has introduced features that further enhance the malware's anti-analysis capabilities, an interactive shell for hands-on keyboard activity, and a Domain Name System (DNS) tunnel for command-and-control (C2) communications.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/HSDR: 检测非 DNS 工具进程发起高频高熵 Base32 子域查询隧道及 Quick Assist 会话后的异常载荷执行。

## 六、一手权威信源

- [Technical Analysis of Zloader 2.9.4.0 - DNS Tunneling - Zscaler ThreatLabz](https://www.zscaler.com/blogs/security-research/inside-zloader-s-latest-trick-dns-tunneling)
- [Technical Analysis of Zloader Updates - Zscaler ThreatLabz](https://www.zscaler.com/jp/blogs/security-research/technical-analysis-zloader-updates)
