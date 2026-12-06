---
title: "[事件] 以色列仿冒Israel Post包裹放行短信钓鱼页窃取信用卡信息"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64A"
region: "以色列"
date: "2026-02"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 以色列仿冒Israel Post包裹放行短信钓鱼页窃取信用卡信息

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿以色列邮政Israel Post的包裹放行缴费网页，被包裹已到局须补缴小额费用放行的话术诱导输入信用卡号、安全码与短信验证码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：以色列 ｜ **时间**：`2026-02`
- **核心摘要**：以色列邮政与国家网络局INCD持续预警大规模包裹钓鱼短信，攻击者伪造Israel Post通知诱导用户进入高仿缴费页，借包裹放行名义套取信用卡全套信息及银行OTP实施盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者群发冒充Israel Post的短信谎称包裹滞留需补费放行 → 2. 受害者点击短信链接进入高仿以色列邮政包裹查询与支付网页 → 3. 页面诱导填写信用卡号、有效期、CVV及随后收到的银行验证码 → 4. 诈骗者实时盗刷受害者信用卡并实施多笔未授权扣款

## 3. 一手通报与诱骗话术原话

> Israel Post (and other legitimate courier companies) will not ask you for sensitive personal information via text messages or email.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击短信中的包裹放行缴费链接，应手动打开以色列邮政官网个人中心核验物流状态，并向INCD 119中心举报可疑链接。

## 5. 一手核验信源

1. [Phone Call or SMS from Scammers: How to Defeat Every Scam and Phishing Message (Israel Post)](https://doar.israelpost.co.il/en/content/fishing)
2. [Israel National Cyber Directorate (INCD): Over 31000 Phishing Attacks Intercepted in 2025](https://www.gov.il/en/pages/phishing190226)
