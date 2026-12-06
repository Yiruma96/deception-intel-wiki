---
title: "[事件] 假冒ChatGPT浏览器扩展借搜索广告诱装窃取Facebook会话"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-65B"
region: "全球 / 社媒与广告账户"
date: "2023-03"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-65B"
  - "端侧界面诱骗"
---

# [事件] 假冒ChatGPT浏览器扩展借搜索广告诱装窃取Facebook会话

## 0. §四.4 界面诱骗一句话自检

> 受害者在Google搜索广告引导的高仿ChatGPT for Google落地页与Chrome应用商店安装界面上，被免费集成ChatGPT搜索侧边栏的话术诱导点击添加并授予浏览器读取权限，导致Facebook会话Cookie被窃并接管广告账户。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-65B` ｜ **活跃地区**：全球 / 社媒与广告账户 ｜ **时间**：`2023-03`
- **核心摘要**：FakeGPT团伙复刻开源项目ChatGPT for Google并植入恶意代码，借Google赞助广告导流至Chrome商店诱骗超9000名用户安装，借助正常AI功能掩护瞬间窃取Facebook会话Cookie并劫持广告账号。

## 2. 端侧用户诱导行为链（四步法）

1. 投放冒充免费ChatGPT浏览器插件的Google赞助搜索广告 → 2. 跳转高仿落地页并引导至Chrome官方商店安装克隆扩展 → 3. 受害者点击添加并授予扩展广泛网页与Cookie访问权限 → 4. 扩展在后台窃取Facebook会话令牌并篡改账号信息接管广告资产

## 3. 一手通报与诱骗话术原话

> Get free ChatGPT right next to your Google search results—add to Chrome in one click.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

切勿通过搜索广告安装热门AI工具扩展，安装前核查扩展所需Cookie读写权限与开源项目官方发布者身份。

## 5. 一手核验信源

1. [Guardio Labs: FakeGPT #2: Open-Source Turned Malicious in Another Variant of the Facebook Account-Stealer Chrome Extension](https://guard.io/labs/fakegpt-2-open-source-turned-malicious-in-another-variant-of-the-facebook-account-stealer)
