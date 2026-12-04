---
title: "[事件] 欧美假冒CEO与高管短信邮件紧急购买礼品卡（CEO Gift Card BEC）"
category: "金融欺诈"
hop: "Hop 26A"
active_period: "2024–2026"
region: "美国及欧美企业"
target_os: "SMS 短信 / 电子邮件 / 礼品卡核销"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 金融欺诈
  - "Hop 26A"
---

# [事件] 欧美假冒CEO与高管短信邮件紧急购买礼品卡（CEO Gift Card BEC）

> **归属类别**：`[金融欺诈] Financial Fraud` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：美国及欧美企业 ｜ **目标端侧**：SMS 短信 / 电子邮件 / 礼品卡核销 ｜ **关联组织/家族**：小额高频 BEC 冒充团伙

## 一、事件核心摘要

FTC 2026 年 1 月预警与 6 月数据报告显示，2025 年全美商业/高管冒充损失近 $10 亿美元；攻击者盯上刚入职员工，伪造 CEO 显示名发短信称“正在开会急需帮忙（urgent favor）”，并将礼品卡改称为“Google certificates”诱导自费购卡并拍背码核销。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 社媒侦察锁定新入职员工：从 LinkedIn 等公开动态识别新员工及公司高管姓名。
- 2. 伪造高管短信制造紧迫：以“正在开会无法接电话，有急事帮忙（urgent favor）”开场。
- 3. 规避敏感词诱购礼品卡：刻意将礼品卡改称“Google certificates”，要求先垫资购买 Apple/Google Play 卡。
- 4. 拍照发背码即时核销：索要卡片背面卡号与 PIN 码照片，数分钟内完成核销转卖。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- FTC 2025 数据：冒充类总损 $35 亿、商业冒充近 $10 亿；规避词：`urgent favor`、`Google certificates`。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别来自外部未认证号码/邮箱冒充领导要求“开会急买礼品卡并拍 PIN 码”高频 BEC 话术。

## 五、一手权威信源

- [FTC Consumer Alert: No, that's not your boss asking you to buy gift cards (2026-01-28)](https://consumer.ftc.gov/consumer-alerts/2026/01/no-thats-not-your-boss-asking-you-buy-gift-cards)
- [FTC Press Release: $3.5 Billion Lost to Imposter Scams in 2025 (2026-06-15)](https://www.ftc.gov/news-events/news/press-releases/2026/06/ftc-data-show-people-reported-losing-3-point-5-billion-imposter-scams-2025)
