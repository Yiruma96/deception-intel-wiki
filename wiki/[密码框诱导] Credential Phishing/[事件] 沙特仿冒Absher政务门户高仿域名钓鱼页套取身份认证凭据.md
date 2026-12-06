---
title: "[事件] 沙特仿冒Absher政务门户高仿域名钓鱼页套取身份认证凭据"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-64A"
region: "沙特阿拉伯"
date: "2024-01"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-64A"
  - "端侧界面诱骗"
---

# [事件] 沙特仿冒Absher政务门户高仿域名钓鱼页套取身份认证凭据

## 0. §四.4 界面诱骗一句话自检

> 受害者在形似absher.sa的高仿沙特内政部Absher政务网页，被协助办理政务服务或更新信息的话术诱导输入个人账户名、密码与验证码。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-64A` ｜ **活跃地区**：沙特阿拉伯 ｜ **时间**：`2024-01`
- **核心摘要**：沙特内政部Absher平台发布安全警示，不法分子注册abshir.sa等形近仿冒域名，通过短信与消息谎称代办政务诱导居民进入高仿登录页，窃取Absher凭据以接管数字身份与关联服务。

## 2. 端侧用户诱导行为链（四步法）

1. 诈骗者向公民与居民发送声称代办或更新Absher服务的涉诈消息与短链 → 2. 受害者点击进入abshir.sa等高仿Absher政务门户网页 → 3. 页面诱导填写身份证号、Absher登录密码及短信动态验证码 → 4. 攻击者利用窃取凭据接管政务数字身份并实施后续金融欺诈

## 3. 一手通报与诱骗话术原话

> Absher platform has warned against exploiting its name in fraud attempts and fake links. It has indicated that the entry to its platform is only through the official website: ABSHER.sa, or via Absher app.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

仅通过官方域名absher.sa或正规应用商店的Absher官方App登录办理业务，切勿点击不明消息中的形近仿冒链接。

## 5. 一手核验信源

1. [Absher alerts users to beware of fraud, suspicious links (Arab News / SPA)](https://www.arabnews.com/saudi-arabia/absher-alerts-users-to-beware-of-fraud-suspicious-links-2446606)
2. [Absher warns against exploiting its name in fraud attempts, fake links (Saudi Gazette)](https://saudigazette.com.sa/article/629329/SAUDI-ARABIA/Absher-warns-against-exploiting-its-name-in-fraud-attempts-fake-links)
