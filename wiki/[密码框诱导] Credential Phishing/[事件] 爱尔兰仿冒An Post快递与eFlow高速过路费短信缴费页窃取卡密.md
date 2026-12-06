---
title: "[事件] 爱尔兰仿冒An Post快递与eFlow高速过路费短信缴费页窃取卡密"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61A"
region: "爱尔兰"
date: "2025-08"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 爱尔兰仿冒An Post快递与eFlow高速过路费短信缴费页窃取卡密

## 0. §四.4 界面诱骗一句话自检

> 受害者在短信跳转的高仿An Post快递补费或eFlow M50高速缴费网页表单中，被欠费滞留话术诱导填写银行卡全号、网银密码与短信OTP验证码遭实时盗刷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：爱尔兰 ｜ **时间**：`2025-08`
- **核心摘要**：诈骗者批量发送冒充爱尔兰邮政An Post欠费包裹或M50高速eFlow未缴过路费的短信，引导受害者点击链接进入高仿缴费网页，填写姓名、银行卡全号、网银密码及一次性OTP验证码后遭实时盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 群发冒充An Post滞留包裹或eFlow欠缴过路费的催缴短信 → 2. 受害者点击链接打开高仿品牌小额缴费网页 → 3. 按界面表单依次提交银行卡信息、密码及短信OTP验证码 → 4. 攻击者实时盗刷银行卡或绑定电子钱包消费

## 3. 一手通报与诱骗话术原话

> The message links to fraudulent An Post branded phishing site where customers are asked to provide personal information and card details.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击短信中的邮政补费或高速过路费链接，应自行访问官方网站核实账单且绝不在外链页面提交OTP。

## 5. 一手核验信源

1. [FraudSMART Alert: An Post Delivery Text Message Scam - FraudSMART](https://www.fraudsmart.ie/2020/04/03/fraudsmart-alert-an-post-delivery-text-message-scam/)
2. [Security Hub - An Post](https://www.anpost.com/Security)
3. [Fraudulent eFlow text messages still being circulated widely - Bank of Ireland](https://www.bankofireland.com/about-bank-of-ireland/press-releases/2023/fraudulent-eflow-text-messages-still-being-circulated-widely/)
