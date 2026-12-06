---
title: "[事件] 南非仿冒SARS税务局退税通知钓鱼页窃取eFiling与网银凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64A"
region: "南非"
date: "2026-07"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 南非仿冒SARS税务局退税通知钓鱼页窃取eFiling与网银凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿南非税务局SARS eFiling退税申领网页，被获批高额退税须验证收款账户的话术诱导输入eFiling账密、银行PIN码与OTP。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：南非 ｜ **时间**：`2026-07`
- **核心摘要**：南非税务局SARS通报新一轮AI生成模板的退税钓鱼浪潮，诈骗者通过短信与邮件谎称纳税人有数万兰特退税待领，引导点击链接至高仿eFiling网页套取税务登录凭据、银行PIN与OTP。

## 2. 端侧用户诱导行为链（四步法）

1. 诈骗者使用AI生成高仿真SARS退税通知经短信与邮件群发 → 2. 诱导纳税人点击链接访问高仿SARS eFiling退税申领网页 → 3. 页面要求输入eFiling用户名密码、银行卡PIN及短信OTP确认收款 → 4. 攻击者窃取税务与网银凭据接管账户并转走资金

## 3. 一手通报与诱骗话术原话

> SARS will never request passwords, one-time pins (OTPs), banking PINs, or eFiling login credentials through email, SMS, social media, or telephone.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击退税短信或邮件中的超链接，务必通过官方SARS eFiling渠道独立核对退税状态并将可疑邮件转发至phishing@sars.gov.za。

## 5. 一手核验信源

1. [Scam alert - 'Tax Return Notification' (SARS)](https://www.sars.gov.za/latest-news/scam-alert-tax-return-notification/)
2. [Scams and Phishing (SARS)](https://www.sars.gov.za/targeting-tax-crime/scams-and-phishing/)
