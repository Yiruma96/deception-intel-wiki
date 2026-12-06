---
title: "[事件] 马来西亚仿冒Touch n Go钱包钓鱼页套取6位PIN与OTP"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61A"
region: "马来西亚"
date: "2025-07"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 马来西亚仿冒Touch n Go钱包钓鱼页套取6位PIN与OTP

## 0. §四.4 界面诱骗一句话自检

> 受害者在短信或社交链接跳转的高仿Touch 'n Go eWallet核验网页中，被“补贴领取或账户风险核验”话术诱导输入手机号、6位PIN与短信OTP遭盗刷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：马来西亚 ｜ **时间**：`2025-07`
- **核心摘要**：诈骗者通过短信或社交消息散播冒充Touch 'n Go eWallet政府补贴、促销或账户异常核验的链接，诱导受害者在高仿网页输入手机号、6位PIN码与短信OTP，进而绑定第三方平台盗刷电子钱包。

## 2. 端侧用户诱导行为链（四步法）

1. 发送冒充TNG eWallet补贴领取或账户风险核验的紧迫链接 → 2. 受害者打开高仿电子钱包登录与核验钓鱼页面 → 3. 界面施压诱导输入手机号、6位PIN码及短信OTP验证码 → 4. 攻击者将受害者钱包关联第三方渠道实施未授权盗刷

## 3. 一手通报与诱骗话术原话

> Their aim is to create panic and pressure you into giving sensitive information like your 6-digit PIN or OTP.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击短信中的电子钱包核验或补贴链接，开启TapSecure一键设备审批并绝不向任何网页泄露6位PIN与OTP。

## 5. 一手核验信源

1. [Security Centre: stay protected from scams - Touch 'n Go eWallet](https://www.touchngo.com.my/ewallet/security-centre/)
2. [Secure your digital wallet in 2025 - Touch 'n Go eWallet](https://www.touchngo.com.my/blog/Digital-wallet-security-tips/)
3. [Building a United Front Against Online Fraud Risk - Bank Negara Malaysia](https://www.bnm.gov.my/ar24b7)
