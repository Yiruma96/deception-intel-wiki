---
title: "[事件] 新加坡假冒熟人来电（Fake Friend Call）与假政府官员（GOIS）连环诈骗"
category: "金融欺诈"
hop: "Hop 22B"
active_period: "2025–2026"
region: "新加坡"
target_os: "移动端语音 / WhatsApp / 网银"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 金融欺诈
  - "Hop 22B"
---

# [事件] 新加坡假冒熟人来电（Fake Friend Call）与假政府官员（GOIS）连环诈骗

> **归属类别**：`[金融欺诈] Financial Fraud` ｜ **活跃周期**：2025–2026 ｜ **主要波及地区**：新加坡 ｜ **目标端侧**：移动端语音 / WhatsApp / 网银 ｜ **关联组织/家族**：东南亚跨境语音电诈团伙

## 一、事件核心摘要

新加坡警察部队（SPF）2025 年度报告及 2026 年 4 月预警显示，假冒熟人来电（2025 年损失 S$470 万，2026 年 3–4 月复燃 146 起/S$31.1 万）与假冒政府官员诈骗（GOIS，3,363 起、损失 S$2.429 亿，同比暴增 123.6%）持续高发。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 猜猜我是谁/官方来电建信：陌生来电或 WhatsApp 谎称“换新号码的熟人”或冒充新加坡金管局（MAS）/警察。
- 2. 编造急事或洗钱指控：熟人局谎称生意周转/急诊借钱；GOIS 局指控受害者涉洗钱并要求配合调查。
- 3. 诱导转账或资金托管：引导通过 PayNow/银行转账至陌生人账户，或将资金转入所谓“安全监管账户”。
- 4. 快速转移资产：款项经本地钱骡账户或加密通道迅速转离新加坡。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- SPF 权威数据：2025 年 GOIS 3,363 起、损失 S$2.429 亿（+123.6%）；Fake Friend Call 2025 年损失 S$470 万，2026 年 3–4 月 146 起/S$31.1 万。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别通话/WhatsApp 中“换新号急借钱”与“MAS/警方要求转账至安全账户”话术并弹出核验提醒。

## 五、一手权威信源

- [Annual Scam and Cybercrime Brief 2025 - Singapore Police Force](https://www.police.gov.sg/docs/spf/SPF/Advisories/Scams/Annual-Scam-and-Cybercrime-Brief-2025.pdf)
- [Police Advisory: Resurgence of Fake Friend Call Scams (2026-04-24) - Singapore Police Force](https://www.police.gov.sg/media-hub/news/2026/04/20260424_police_advisory_resurgence_of_fake_friend_call_scams)
