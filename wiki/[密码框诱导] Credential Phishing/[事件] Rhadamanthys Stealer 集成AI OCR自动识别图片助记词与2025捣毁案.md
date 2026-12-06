---
title: "[事件] Rhadamanthys Stealer 集成AI OCR自动识别图片助记词与2025捣毁案"
category: "密码框诱导"
hop: "Hop 31B"
active_period: "2022–2025-11（Operation Endgame 捣毁）"
region: "北美、南美及全球"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - 密码框诱导
  - "Hop 31B"
---

# [事件] Rhadamanthys Stealer 集成AI OCR自动识别图片助记词与2025捣毁案

> **归属类别**：`[密码框诱导] Credential Phishing` ｜ **活跃周期**：2022–2025-11（Operation Endgame 捣毁） ｜ **主要波及地区**：北美、南美及全球 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：kingcrete2022（月租 $250–$500）

## 一、事件核心摘要

Recorded Future 与 Proofpoint 披露 C++ 模块化窃密器 Rhadamanthys（v0.7.0）率先在端侧集成 AI OCR 光学字符识别引擎，自动扫描用户本地截屏与照片提取加密货币钱包助记词；2025 年 11 月国际执法机构在 **Operation Endgame** 持续行动中成功捣毁其核心基础设施。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 钓鱼邮件/ClickFix/假 MSI 投递：经 TA585 等团伙邮件、恶意广告或 ClickFix 诱导运行载荷。
- 2. 多阶段反分析加载：借 MSI 或 PowerShell 延迟重执行绕过沙箱动态行为查杀。
- 3. 端侧 AI OCR 扫图偷助记词：调用内置 OCR 引擎扫描图片提取钱包助记词，并窃取浏览器凭据与 Cookie。
- 4. 加密外传盗币：将识别出的助记词文本与凭据回传 C2（至 2025-11 遭 Operation Endgame 打击）。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 作者代号：`kingcrete2022`；标志性能力：v0.7.0 端侧 AI OCR 扫图提取加密助记词；2025-11 遭捣毁。

## 四、一手权威报告逐字原话

> The standout feature in version 0.7.0 is its integration of OCR technology. This innovation enables Rhadamanthys to automatically extract cryptocurrency wallet seed phrases from images, making it one of the first stealers to use AI in this way.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- HSDR: 监控陌生后台进程批量扫描 `Pictures`/`Desktop` 图片文件并同步读取浏览器凭据库。

## 六、一手权威信源

- [Rhadamanthys Stealer Adds Innovative AI Feature in Version 0.7.0 - Recorded Future](https://www.recordedfuture.com/research/rhadamanthys-stealer-adds-innovative-ai-feature-version)
- [Operation Endgame Quakes Rhadamanthys - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/operation-endgame-quakes-rhadamanthys)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202602_Rhadamanthys_ForgedSig_BlogspotMultiSlash_JS_31030324|Windows 2026-02 Rhadamanthys 假发票 JS（伪造 // SIG // 签名块 + Google Blogspot 多斜杠假 PDF 载荷托管实样）]]（`31030324a813` · `Windows` · 本地实样已落盘）
