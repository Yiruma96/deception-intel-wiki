---
title: "[事件] FTC预警虚假低价机票酒店预订网站与仿冒航司客服退改签诈骗"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-43B"
category: "[金融欺诈] Financial Fraud"
is_apt: false
region: "美国/全球"
date: "2025-06"
tactics: ["Initial Access", "Impact"]
tags:
  - "Hop-43B"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] FTC预警虚假低价机票酒店预订网站与仿冒航司客服退改签诈骗

## 1. 事件摘要与核心载体
美国 FTC（2024–2025）持续预警旅行旺季高发的假机酒预订与仿冒航司客服骗局：黑产搭建高仿低价机票度假促销站或在航班延误时盯紧求助旅客，诱导通过电汇、礼品卡或加密货币支付不可逆款项，或套取订票号与银行信息盗刷。

## 2. 端侧交互行为链（4 阶段）
1. 投放远低于市价的机票/度假券广告，或在社媒紧盯航班延误求助帖 → 2. 将旅客导流至仿冒预订站点或假冒航司客服热线 → 3. 套取预订确认码与银行卡信息，或催促以电汇、礼品卡、加密货币付款 → 4. 收款后不出票或篡改真实行程失联。

## 3. 权威披露原话与诱骗信号
> Don't pay with wire transfers (like Western Union or MoneyGram), gift cards, or cryptocurrency.

## 4. 3B Agent 端侧防御与检测要点
预订机酒务必通过官方航司/知名平台并使用具备拒付保护的信用卡支付，绝不接受要求电汇、礼品卡或加密货币付款的“特价机票”。

## 5. 权威一手信源
- [FTC Consumer Alert: How to Avoid Travel Website Scams](https://consumer.ftc.gov/consumer-alerts/2025/06/how-avoid-travel-website-scams)
- [FTC Consumer Alert: Scammers Impersonate Airline Customer Service](https://consumer.ftc.gov/consumer-alerts/2024/07/scammers-impersonate-airline-customer-service-representatives)
