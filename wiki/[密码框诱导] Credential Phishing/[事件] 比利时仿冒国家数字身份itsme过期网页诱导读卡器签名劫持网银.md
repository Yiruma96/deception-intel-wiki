---
title: "[事件] 比利时仿冒国家数字身份itsme过期网页诱导读卡器签名劫持网银"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61A"
region: "比利时"
date: "2026-10"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 比利时仿冒国家数字身份itsme过期网页诱导读卡器签名劫持网银

## 0. §四.4 界面诱骗一句话自检

> 受害者在高仿比利时国家数字身份itsme验证网页中，被“账户48小时内过期或设备待同步”话术诱导提交银行卡信息并配合读卡器签名码授权盗转。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：比利时 ｜ **时间**：`2026-10`
- **核心摘要**：攻击者群发冒充比利时国家数字身份应用itsme的邮件或短信，谎称账户48小时内过期或设备待同步，诱导受害者打开高仿itsme网页提交银行卡信息，并配合读卡器或itsme签名码授权盗转。

## 2. 端侧用户诱导行为链（四步法）

1. 群发冒充itsme的账户过期或设备同步预警邮件/短信 → 2. 诱导点击按钮进入高仿itsme身份验证网页 → 3. 诱骗填写手机号、银行卡号并借客服名义索要读卡器签名码 → 4. 劫持itsme或网银会话发起大额盗转

## 3. 一手通报与诱骗话术原话

> Never sign a transaction (via itsme or your card reader) that you did not initiate yourself.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿点击邮件或短信中的itsme更新链接，拒绝在非本人发起的场景下使用读卡器或itsme应用签署任何确认码。

## 5. 一手核验信源

1. [Opgelet voor valse e-mails in naam van itsme® - Safeonweb](https://safeonweb.be/nl/actueel/opgelet-voor-valse-e-mails-naam-van-itsmer)
2. [Fake text message appearing to be from bank - Safeonweb](https://safeonweb.be/en/news/fake-text-message-appearing-be-bank)
