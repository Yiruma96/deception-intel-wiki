---
title: "[事件] 澳洲ACCC预警2026报税季高仿myGov与ATO退税钓鱼网页窃身份"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-50A"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "澳大利亚"
date: "2026-06"
ui_self_check: "受害者在仿冒 myGov/ATO 登录网页，被“退税待领/紧急核验”话术诱导提交 myGov 账密与银行卡号。"
tags:
  - "Hop-50A"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] 澳洲ACCC预警2026报税季高仿myGov与ATO退税钓鱼网页窃身份

## 0. §四.4 界面诱骗一句话自检
> 受害者在仿冒 myGov/ATO 登录网页，被“退税待领/紧急核验”话术诱导提交 myGov 账密与银行卡号。

## 1. 事件摘要与核心载体
澳大利亚 ACCC Scamwatch 联合税务局（ATO）2026 年 6 月针对报税季高仿 myGov 钓鱼发布预警：诱导点击非 `.gov.au` 链接进入假登录页窃取 myGov 账号密码与身份信息，进而冒名申领欺诈退税。

## 2. 端侧交互行为链（4 阶段）
1. 接收伪造 ATO 退税或核验邮件/短信 → 2. 点击非 `.gov.au` 仿冒域名链接 → 3. 在高仿 myGov 登录页提交账密与银行卡 → 4. 身份被盗用冒领真实退税款。

## 3. 权威披露原话与界面诱骗信号
> use your stolen personal information, including your myGov sign in details, to commit fraud in your name.

## 4. 3B Agent 端侧防御与检测要点
端侧浏览器严格拦截非 `.gov.au` 域名渲染 myGov 官方登录界面并提示用户使用官方 App。

## 5. 权威一手信源
- [Australia Scamwatch: ATO & myGov Impersonation Scams](https://www.scamwatch.gov.au/about-us/news-and-alerts/australian-taxation-office-ato-and-mygov-impersonation-scams)
