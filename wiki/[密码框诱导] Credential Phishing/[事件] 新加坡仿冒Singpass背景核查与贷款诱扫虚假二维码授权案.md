---
title: "[事件] 新加坡仿冒Singpass背景核查与贷款诱扫虚假二维码授权案"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-66A"
region: "新加坡"
date: "2024-05"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-66A"
  - "端侧界面诱骗"
---

# [事件] 新加坡仿冒Singpass背景核查与贷款诱扫虚假二维码授权案

## 0. §四.4 界面诱骗一句话自检

> 受害者在手机Singpass应用扫码登录授权确认界面，被骗徒在WhatsApp或Telegram以“入职背景核查或代办贷款需验证资料”话术诱导，扫描对方发来的Singpass二维码并批准授权致身份被盗开户申贷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66A` ｜ **活跃地区**：新加坡 ｜ **时间**：`2024-05`
- **核心摘要**：新加坡骗徒以虚假招聘背调或代办贷款为幌子，向受害者发送截取自正规网站的Singpass登录二维码，诱骗其在Singpass应用内扫码确认授权，随即盗用身份开户或申贷。

## 2. 端侧用户诱导行为链（四步法）

1. 在Telegram或WhatsApp以虚假招聘背调或办贷接触受害者 → 2. 发送截取自银行或官网的Singpass登录二维码截图 → 3. 诱导用手机Singpass扫码并点击确认授权 → 4. 篡改联系方式并冒名开设银行账户或骗取贷款

## 3. 一手通报与诱骗话术原话

> the scammer would send screenshots of Singpass QR codes for the victim to scan through their mobile devices to authorise profile information retrieval

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

绝不扫描他人通过聊天软件或短信发来的Singpass二维码截图，扫码确认前务必核对屏幕显示的授权机构名称。

## 5. 一手核验信源

1. [Singapore Police Force: Police Advisory On Job Scams Involving The Relinquishing Of Singpass Credentials](https://www.police.gov.sg/media-hub/news/2024/05/20240517_police_advisory_on_job_scams_involving_the_relinquishing_of_singpass_credentials)
2. [Singapore Police Force: Man Arrested For A Series Of Cheating Cases Amounting To More Than 2 Million](https://www.police.gov.sg/media-hub/news/2024/08/20240817_man_arrested_for_a_series_of_cheating_cases_amounting_to_more_than_2_million)
