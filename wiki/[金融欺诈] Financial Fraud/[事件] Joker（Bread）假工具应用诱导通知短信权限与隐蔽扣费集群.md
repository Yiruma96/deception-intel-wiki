---
title: "[事件] Joker（Bread）假工具应用诱导通知短信权限与隐蔽扣费集群"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-58B"
region: "全球"
date: "2020-01"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-58B"
  - "端侧界面诱骗"
---

# [事件] Joker（Bread）假工具应用诱导通知短信权限与隐蔽扣费集群

## 0. §四.4 界面诱骗一句话自检

> 受害者在Play商店合法工具外壳应用界面中被诱导授予通知监听或短信读取权限，导致应用在后台通过隐蔽WebView自动模拟点击确认并拦截验证码完成运营商增值扣费。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58B` ｜ **活跃地区**：全球 ｜ **时间**：`2020-01`
- **核心摘要**：Google安全团队披露Joker（又称Bread）长期伪装合法工具潜伏Play商店并借版本更新投毒。应用先诱导用户授予通知读取或短信权限，随后借助隐蔽WebView与自动拦截验证码机制完成运营商增值扣费。

## 2. 端侧用户诱导行为链（四步法）

1. 以洁净工具应用上架积累口碑并通过更新下发恶意模块 → 2. 借助正常工具界面诱导授予通知监听或短信权限 → 3. 后台打开付费订阅页并自动模拟点击确认 → 4. 拦截短信验证码完成扣费且提供虚假退订号码

## 3. 一手通报与诱骗话术原话

> The billing process commences even if you don't hit the “Confirm” button.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧防护应严格限制非通讯类应用申请通知监听与短信读取权限，并监控后台不可见WebView发起的运营商计费页面请求。

## 5. 一手核验信源

1. [PHA Family Highlights: Bread (and Friends) - Google Online Security Blog](https://security.googleblog.com/2020/01/pha-family-highlights-bread-and-friends.html)
