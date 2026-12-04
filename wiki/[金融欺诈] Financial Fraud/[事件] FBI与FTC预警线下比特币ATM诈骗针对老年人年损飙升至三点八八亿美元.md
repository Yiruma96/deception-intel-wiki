---
title: "[事件] FBI与FTC预警线下比特币ATM诈骗针对老年人年损飙升至三点八八亿美元"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-41A"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国"
date: "2026-05"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-41A"
  - "RealWorldCase"
---

# [事件] FBI与FTC预警线下比特币ATM诈骗针对老年人年损飙升至三点八八亿美元

## 1. 事件摘要与核心载体
FBI IC3（PSA260515-2）与 FTC 连续发布预警：全美线下比特币 ATM（CVC Kiosk）诈骗由 2024 年的 2.467 亿美元激增 58% 至 2025 年的 **3.88 亿美元**（超 13,400 起，其中 50 岁以上群体损失超 3.02 亿美元；60 岁以上老年人受损概率为年轻人的 3 倍以上）。骗子冒充政府或客服全程通话遥控老人取现扫码塞入比特币 ATM。

## 2. 端侧交互行为链（4 阶段）
1. 借假冒微软/苹果安全弹窗、银行或政府执法来电恐吓受害者账户涉洗钱 → 2. 实施信息隔离，全程保持通话指挥老年人从银行或退休账户提取数万美元现金 → 3. 遥控引导前往附近便利店/加油站的比特币 ATM 并发送诈骗者钱包二维码 → 4. 诱骗扫码连续塞入现金，资产扣除高额手续费后不可逆转入海外地址。

## 3. 权威披露原话与诱骗信号
> In 2025, the IC3 received more than 13,400 complaints reporting the use of cryptocurrency kiosks, with losses over $388 million — a 23% increase in complaints and a 58% increase in losses from 2024.

## 4. 3B Agent 端侧防御与检测要点
任何政府、法院或银行风控绝不会要求前往比特币 ATM 存入现金“保护资金”；端侧适老防护对“通话中导航搜索 Bitcoin ATM + 收到陌生收款二维码”触发强预警。

## 5. 权威一手信源
- [FBI IC3 PSA260515-2: Cryptocurrency Kiosk Complaint Data](https://www.ic3.gov/PSA/2026/PSA260515-2)
- [FTC Data Spotlight: Bitcoin ATMs - A Payment Portal for Scammers](https://www.ftc.gov/news-events/data-visualizations/data-spotlight/2024/09/bitcoin-atms-payment-portal-scammers)
