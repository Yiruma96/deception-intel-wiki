---
title: "[事件] 欧美假冒法院陪审团缺席逮捕令胁迫Zelle与加密ATM保释金诈骗"
category: "金融欺诈"
hop: "Hop 26A"
active_period: "2024–2026"
region: "美国多州（含监狱走私手机团伙）"
target_os: "改号语音电话 / 伪造逮捕令 PDF / Zelle / 比特币 ATM"
schema_version: v2.1
status: verified
sources_count: 3
tags:
  - 事件档案
  - 金融欺诈
  - "Hop 26A"
---

# [事件] 欧美假冒法院陪审团缺席逮捕令胁迫Zelle与加密ATM保释金诈骗

> **归属类别**：`[金融欺诈] Financial Fraud` ｜ **活跃周期**：2024–2026 ｜ **主要波及地区**：美国多州（含监狱走私手机团伙） ｜ **目标端侧**：改号语音电话 / 伪造逮捕令 PDF / Zelle / 比特币 ATM ｜ **关联组织/家族**：政府冒充诈骗团伙（2026-11 起诉 14 名监狱嫌疑人）

## 一、事件核心摘要

FTC 2025 年录得政府冒充损失约 $9.2 亿（IC3 录得 $7.979 亿）；2026 年 11 月美国司法部与 FBI 起诉佐治亚州监狱团伙等嫌疑人，其冒充联邦法警谎称受害人缺席陪审团已签发联邦逮捕令，全程监控通话胁迫经 Zelle、礼品卡或比特币 ATM 缴保释金。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 伪造法警来电精准报信息：改号显示真实法院/警局号码，报出受害人住址及当地真实法官姓名。
- 2. 虚构逮捕令并禁止挂断：谎称缺席陪审团已签发联邦逮捕令，恐吓挂断电话即派警上门抓捕。
- 3. 发送伪造联邦文书加压：通过短信/邮件发去伪造逮捕令 PDF 强化心理压迫。
- 4. 不可逆通道缴纳保释金：指挥前往比特币 ATM、购买礼品卡或经 Zelle 支付所谓“保释金/罚金”。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- FTC 2025 政府冒充损失 $9.2 亿；FBI IC3 2025 统计 32,424 起、$797,943,193。

## 四、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别通话中“missed jury duty + federal arrest warrant + Zelle/gift card/Bitcoin ATM”必为政府冒充诈骗。

## 五、一手权威信源

- [FTC Consumer Alert: Missed Jury Duty Scam (2025-03-07)](https://consumer.ftc.gov/consumer-alerts/2025/03/call-or-email-saying-you-missed-jury-duty-and-need-pay-its-scam)
- [FBI Charlotte Warning on Fake Federal Arrest Warrants (2024-06-28)](https://www.fbi.gov/contact-us/field-offices/charlotte/news/fbi-and-us-attorneys-in-north-carolina-warn-of-new-jury-scam)
- [FBI/DOJ Largest-Ever Crackdown on Scammers (2026-11-24)](https://www.fbi.gov/news/press-releases/justice-department-announces-largest-ever-crackdown-on-scammers-targeting-over-800-defendants-to-protect-americans-from-fraud)
