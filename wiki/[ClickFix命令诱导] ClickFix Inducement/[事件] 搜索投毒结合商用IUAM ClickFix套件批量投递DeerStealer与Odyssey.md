---
title: "[事件] 搜索投毒结合商用IUAM ClickFix套件批量投递DeerStealer与Odyssey"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球"
date: "2025-10"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 搜索投毒结合商用IUAM ClickFix套件批量投递DeerStealer与Odyssey

## 0. §四.4 界面诱骗一句话自检

> 受害者经搜索引擎投毒或恶意广告进入由IUAM ClickFix套件生成的假浏览器验证页，被诱导按操作系统指引粘贴执行剪贴板命令，从而感染DeerStealer或Odyssey窃密器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球 ｜ **时间**：`2025-10`
- **核心摘要**：2025年10月Unit 42首次曝光商用钓鱼套件IUAM ClickFix Generator，攻击者结合SEO投毒与恶意广告导流（Push Security统计2026年80%经搜索触发），跨平台投递DeerStealer与Odyssey。

## 2. 端侧用户诱导行为链（四步法）

1. 用户搜索工具或模板误点SEO投毒与恶意广告 → 2. 跳转IUAM套件生成的跨平台假验证页面 → 3. 识别系统并诱导粘贴剪贴板恶意执行命令 → 4. 分别在Windows与macOS植入DeerStealer与Odyssey窃密器

## 3. 一手通报与诱骗话术原话

> Complete browser verification to confirm you are not automated traffic.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

警惕搜索引擎推广结果与陌生工具站弹出的命令式验证步骤，企业侧应部署浏览器威胁防护拦截已知ClickFix套件特征。

## 5. 一手核验信源

1. [The ClickFix Factory: First Exposure of IUAM ClickFix Generator - Unit 42](https://unit42.paloaltonetworks.com/clickfix-generator-first-of-its-kind/)
2. [The numbers behind ClickFix attacks in H2 2026 - Push Security](https://pushsecurity.com/blog/the-state-of-clickfix-by-detection-data)
