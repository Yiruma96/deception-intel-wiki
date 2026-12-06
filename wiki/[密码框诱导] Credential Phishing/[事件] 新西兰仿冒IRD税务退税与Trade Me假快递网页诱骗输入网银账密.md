---
title: "[事件] 新西兰仿冒IRD税务退税与Trade Me假快递网页诱骗输入网银账密"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-61A"
region: "新西兰"
date: "2026-03"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-61A"
  - "端侧界面诱骗"
---

# [事件] 新西兰仿冒IRD税务退税与Trade Me假快递网页诱骗输入网银账密

## 0. §四.4 界面诱骗一句话自检

> 受害者在非govt.nz域名的高仿myIR退税页或假Trade Me快递收款网页中，被退税领款话术诱导输入账户凭据、税务资料与银行卡信息。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-61A` ｜ **活跃地区**：新西兰 ｜ **时间**：`2026-03`
- **核心摘要**：攻击者趁报税季仿冒新西兰税务局IRD发送退税短信邮件，或冒充Trade Me买家发送假快递收款链接，将受害者导入高仿myIR或网银登录页面，诱骗输入账号密码与银行卡信息窃取资金。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充IRD发退税通知或伪装Trade Me买家发快递收款链接 → 2. 受害者点击跳转至非govt.nz域名的高仿myIR或网银页 → 3. 界面诱导输入账户凭据、个人税务资料与收款银行卡信息 → 4. 攻击者窃取身份与网银权限实施盗转

## 3. 一手通报与诱骗话术原话

> IR will never put links to myIR or refund amounts in emails or texts.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

税务局绝不在短信或邮件中附带myIR直达链接或退税金额，务必手动输入ird.govt.nz登录并核查浏览器真实域名。

## 5. 一手核验信源

1. [Be alert to scammers this 2026 tax season - Own Your Online (NCSC NZ)](https://www.ownyouronline.govt.nz/news-and-alerts/be-alert-to-scammers-this-2026-tax-season/)
2. [Protect yourself against email scams - Own Your Online (NCSC NZ)](https://www.ownyouronline.govt.nz/personal/get-protected/guides/protect-yourself-against-phishing-emails/)
