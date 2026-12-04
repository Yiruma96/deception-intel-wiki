---
title: "[事件] AsyncRAT与VenomRAT 滥用TryCloudflare隧道投递及2025主嫌落网案"
category: "ClickFix命令诱导"
hop: "Hop 31B"
active_period: "2024–2026-01（2025-11 逮捕 VenomRAT 作者）"
region: "拉美、西欧、北美及全球酒店航空企业"
target_os: "Windows"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 31B"
---

# [事件] AsyncRAT与VenomRAT 滥用TryCloudflare隧道投递及2025主嫌落网案

> **归属类别**：`[ClickFix命令诱导] ClickFix Inducement` ｜ **活跃周期**：2024–2026-01（2025-11 逮捕 VenomRAT 作者） ｜ **主要波及地区**：拉美、西欧、北美及全球酒店航空企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：TA558 等大规模钓鱼团伙

## 一、事件核心摘要

Proofpoint 与 Trend Micro（2026-01）披露 AsyncRAT 与 VenomRAT（Quasar 衍生版，TA558 占其活动 58%）频繁借假发票/投诉/航空包机邮件附 `.pdf.url` 与 TryCloudflare WebDAV 隧道传播；2025 年 11 月美欧在 **Operation Endgame** 中查封 `venomlicense.com` 并在希腊逮捕 VenomRAT 开发者。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 假发票/包机 `.pdf.url` 投递：发送含双扩展名 `.pdf.url` 或 Dropbox 链接的钓鱼邮件并伴随正常 PDF 诱饵。
- 2. TryCloudflare 临时隧道加载：利用云隧道挂载远程 WebDAV 或经 JS/PowerShell 拉取便携 Python 与批处理。
- 3. 启动项批处理与进程注入：写 `ahke.bat`/`olsm.bat` 持久化并将 RAT 载荷注入 `explorer.exe`。
- 4. 远控窃密与勒索横向：连回 DuckDNS 动态 C2 执行击键记录、截屏与后续勒索载荷投递。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 2025-11-13 查封域：`remotesystem.in`、`venomlicense.com`（主嫌希腊落网）；隧道：TryCloudflare WebDAV。

## 四、一手权威报告逐字原话

> On 13 November 2025, U.S. and international law enforcement announced the disruption of VenomRAT infrastructure and the arrest of the malware's creator as part of ongoing Operation Endgame efforts.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- SG/HSDR: 拦截邮件附件 `.pdf.url` 指向 `trycloudflare.com` 挂载 WebDAV 并触发 WSH/PowerShell。

## 六、一手权威信源

- [Security brief: VenomRAT is defanged - Proofpoint](https://www.proofpoint.com/us/blog/threat-insight/security-brief-venomrat-defanged)
- [Analyzing a Multi-Stage AsyncRAT Campaign via MDR - Trend Micro (2026-01)](https://www.trendmicro.com/en/research/26/a/analyzing-a-a-multi-stage-asyncrat-campaign-via-mdr.html)
