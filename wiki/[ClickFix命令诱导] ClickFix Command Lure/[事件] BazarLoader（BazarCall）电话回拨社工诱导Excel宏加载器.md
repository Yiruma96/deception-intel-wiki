---
title: "[事件] BazarLoader（BazarCall）电话回拨社工诱导Excel宏加载器"
category: "ClickFix命令诱导"
hop: "Hop 23B"
active_period: "2021–2024"
region: "北美与欧洲企业"
target_os: "Windows"
schema_version: v2.1
status: verified
sources_count: 1
tags:
  - 事件档案
  - ClickFix命令诱导
  - "Hop 23B"
---

# [事件] BazarLoader（BazarCall）电话回拨社工诱导Excel宏加载器

> **归属类别**：`[ClickFix命令诱导] ClickFix Command Lure` ｜ **活跃周期**：2021–2024 ｜ **主要波及地区**：北美与欧洲企业 ｜ **目标端侧**：Windows ｜ **关联组织/家族**：TrickBot / Conti 关联团伙

## 一、事件核心摘要

Unit 42 剖析的 BazarCall（回调钓鱼）模式完全绕过邮件附件扫描：向目标发送不含链接和附件的“免费试用即将自动扣费”邮件，诱使受害者主动拨打客服热线，由真人接线员一步步引导访问网站并启用 Excel 宏运行 BazarLoader。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 干净邮件触发回拨：发送无附件、无恶意链接的订阅续费账单邮件，仅留一个客服电话号码。
- 2. 真人客服语音引导：受害者拨号退订时，接线员引导其打开仿冒退订网站并输入专属退订码。
- 3. 诱导下载并启用宏：网站下发含恶意宏的 Excel/Word 文档，客服在线语音指导点击“启用内容”。
- 4. 落地加载器与内网勒索：宏代码静默拉取 BazarLoader DLL，为后续 Cobalt Strike 与勒索软件提供入口。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 标志性模式：Callback Phishing（BazarCall）— 邮件无链接 → 电话语音引导 → 启用宏文档。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别“高额自动续费+要求拨打退订电话并下载表格取消”典型回调钓鱼剧本；HSDR: 阻断 Office 宏外连下载。

## 五、一手权威信源

- [BazarLoader / BazarCall Malware Analysis - Unit 42](https://unit42.paloaltonetworks.com/bazarloader-malware/)
