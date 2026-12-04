---
title: "[事件] GuLoader（CloudEyE）NSIS壳反分析与2025下半年30倍激增加载器"
category: "ClickFix命令诱导"
hop: "Hop 23B"
active_period: "2025–2026"
region: "欧美及全球企业"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 23B"
---

# [事件] GuLoader（CloudEyE）NSIS壳反分析与2025下半年30倍激增加载器

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2025–2026 ｜ **主要波及地区**：欧美及全球企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：GuLoader / CloudEyE 运营生态

## 一、事件核心摘要

ESET《2025 下半年威胁报告》披露老牌壳加载器 GuLoader（CloudEyE）检测量环比暴增 30 倍，主要经外贸/发票钓鱼邮件投递 NSIS 封装载荷（如 `cc6860e4...`），集成高频矢量异常处理（VEH）反调试并拉取加密窃密木马。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 商贸发票钓鱼投递：以采购订单、SWIFT 付款单或报关文件为饵发送含加密压缩包/VBS/NSIS 安装包的邮件。
- 2. NSIS 壳强反沙箱：运行后利用数百处 INT3/单步异常触发 VEH 反调试并扫描虚拟机与分析工具。
- 3. 云端拉取加密载荷：从 Google Drive、OneDrive 或被入侵服务器下载经 XOR 加密的二阶段 Shellcode。
- 4. 进程镂空部署窃密器：将 Agent Tesla、Remcos RAT、FormBook 或 Lumma 注入合法系统进程内存运行。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- ESET H2 2025 统计：检测量激增 30 倍；NSIS 典型样本 SHA-256 前缀：`cc6860e4...`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 检测邮件附件触发的 NSIS 进程伴随异常高频内存解密与进程镂空（Process Hollowing）行为。

## 五、一手权威信源

- [ESET Threat Report H2 2025 (PDF)](https://web-assets.esetstatic.com/wls/en/papers/threat-reports/eset-threat-report-h22025.pdf)
- [Unit 42 Malware Detection Accuracy & GuLoader Analysis](https://unit42.paloaltonetworks.com/malware-detection-accuracy/)
