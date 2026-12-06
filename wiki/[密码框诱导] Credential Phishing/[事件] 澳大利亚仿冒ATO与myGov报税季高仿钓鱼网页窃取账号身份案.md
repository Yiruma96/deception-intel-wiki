---
title: "[事件] 澳大利亚仿冒ATO与myGov报税季高仿钓鱼网页窃取账号身份案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-66A"
region: "澳大利亚"
date: "2026-06"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-66A"
  - "端侧界面诱骗"
---

# [事件] 澳大利亚仿冒ATO与myGov报税季高仿钓鱼网页窃取账号身份案

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒澳大利亚税务局（ATO）与myGov的高仿登录网页界面，被“报税季紧急退税通知需立即登录myGov核对”邮件或短信话术诱导，输入myGov账号密码与个人财务信息导致身份遭盗用行骗。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66A` ｜ **活跃地区**：澳大利亚 ｜ **时间**：`2026-06`
- **核心摘要**：澳洲诈骗团伙趁报税季冒充税务局（ATO）与myGov发送带有官方徽标的紧急退税邮件或短信，诱骗民众点击链接进入高仿myGov登录页面输入账号密码，进而实施身份金融欺诈。

## 2. 端侧用户诱导行为链（四步法）

1. 报税季群发冒充ATO或myGov且带官方徽标的退税通知 → 2. 制造紧迫感诱导点击非.gov.au域名的链接 → 3. 在高仿myGov登录页窃取账号密码与身份财务资料 → 4. 盗用受害者myGov身份冒名申领退税或实施金融欺诈

## 3. 一手通报与诱骗话术原话

> The scammers may then use your stolen personal information, including your myGov sign in details, to commit fraud in your name.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

ATO不会在短信或邮件中附带myGov登录链接，查税退税务必手动输入官网网址或使用官方App。

## 5. 一手核验信源

1. [Scamwatch Australia: Australian Taxation Office (ATO) and 'myGov' impersonation scams](https://www.scamwatch.gov.au/about-us/news-and-alerts/australian-taxation-office-ato-and-mygov-impersonation-scams)
