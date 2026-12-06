---
title: "[事件] 菲律宾仿冒GCash与Maya升级中奖钓鱼页套取MPIN与OTP盗刷"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61A"
region: "菲律宾"
date: "2024-03"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 菲律宾仿冒GCash与Maya升级中奖钓鱼页套取MPIN与OTP盗刷

## 0. §四.4 界面诱骗一句话自检

> 受害者在短信与邮件链接跳转的高仿GCash/Maya登录核验网页中，被“中奖领奖或账户限期升级”话术诱导输入手机号、MPIN与短信OTP，导致钱包遭异地接管转空。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：菲律宾 ｜ **时间**：`2024-03`
- **核心摘要**：攻击者发送冒充GCash或Maya账户升级、中奖领奖或安全核验的短信与邮件链接，诱导受害者在伪造登录界面输入手机号、MPIN及一次性OTP验证码，随后远程注册新设备接管电子钱包并盗转余额。

## 2. 端侧用户诱导行为链（四步法）

1. 群发冒充GCash/Maya中奖、账户升级或限期验证的钓鱼链接 → 2. 受害者打开高仿电子钱包登录与安全核验网页 → 3. 按网页提示依次填入手机号、MPIN密码与短信OTP → 4. 攻击者绕过校验接管钱包账户并秒级转空余额

## 3. 一手通报与诱骗话术原话

> GCash will NEVER send you links via SMS/email or ask for your MPIN/OTP.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

牢记GCash与Maya绝不会经短信或邮件发送登录链接，开启Account Secure单设备绑定与生物识别并严禁外泄MPIN/OTP。

## 5. 一手核验信源

1. [How can I protect my GCash account? - GCash Help Center](https://help.gcash.com/hc/en-us/articles/19578518834457-How-can-I-protect-my-GCash-account)
2. [Primer on Cybercrime Investigation - PNP Anti-Cybercrime Group](https://acg.pnp.gov.ph/wp-content/uploads/2024/03/Primer-on-Cybercrime-Investigation.pdf)
