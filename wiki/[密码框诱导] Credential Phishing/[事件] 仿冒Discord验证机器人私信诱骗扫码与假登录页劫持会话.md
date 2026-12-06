---
title: "[事件] 仿冒Discord验证机器人私信诱骗扫码与假登录页劫持会话"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64B"
region: "全球"
date: "2024-06"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64B"
  - "端侧界面诱骗"
---

# [事件] 仿冒Discord验证机器人私信诱骗扫码与假登录页劫持会话

## 0. §四.4 界面诱骗一句话自检

> 受害者在Discord私信聊天框及跳转的高仿登录验证界面中，被伪装成审核机器人或被盗好友的“违规曝光/账号误报封禁”话术诱导扫描登录二维码或输入账密，导致会话被劫持。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64B` ｜ **活跃地区**：全球 ｜ **时间**：`2024-06`
- **核心摘要**：攻击者用被盗好友号或伪装Discord审核验证机器人发私信，以账号遭误报封禁或曝光为由制造恐慌，诱骗点击假登录页或扫描恶意二维码，劫持账号会话并自动扩散。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者通过被盗好友账号或伪造审核验证机器人向目标发送私信，谎称其遭误报封禁或出现在曝光频道 → 2. 受害者出于焦虑点击私信内链接进入高仿Discord登录或验证页面 → 3. 页面要求重新输入账号密码或用手机端扫描所谓“身份核验二维码” → 4. 受害者扫码确认或提交凭据后，攻击者立即窃取有效会话令牌接管账号并向联系人继续群发钓鱼消息

## 3. 一手通报与诱骗话术原话

> Visitors to the channel are asked to log in via a QR code, and users of Discord are reporting losing access to their account after taking this step.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

绝不扫描他人私信或外部网页发送的Discord登录二维码，并在账号中开启双因素认证及陌生人私信过滤。

## 5. 一手核验信源

1. [Discord Scams: How to Spot Them and Protect Your Account - Kaspersky](https://me-en.kaspersky.com/resource-center/threats/discord-scams)
2. [Discord Shame channel goes phishing - Malwarebytes](https://www.malwarebytes.com/blog/news/2022/07/discord-shame-channel-goes-phishing)
