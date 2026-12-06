---
title: "[事件] 假文档核验与PDF诱饵网页诱导Win+R投递Latrodectus与HijackLoader"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "北美/欧洲"
date: "2025-07"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 假文档核验与PDF诱饵网页诱导Win+R投递Latrodectus与HijackLoader

## 0. §四.4 界面诱骗一句话自检

> 受害者在假冒DocuSign或文档查看验证的网页界面，被尾注伪装成云端身份码的修复指引诱导按Win+R粘贴执行命令，导致下载恶意MSI并侧载Latrodectus加载器。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：北美/欧洲 ｜ **时间**：`2025-07`
- **核心摘要**：2025年7月Unit 42披露Latrodectus借ClickFix假文档核验页传播，以注释伪装隐藏PowerShell指令并下载MSI侧载libcef.dll；2026年6月Zscaler亦观测到PDF诱饵ClickFix投递HijackLoader。

## 2. 端侧用户诱导行为链（四步法）

1. 访问被入侵站点跳转至假文档或PDF核验页 → 2. 页面注入尾带Cloud Identificator注释的命令 → 3. 诱导Win+R粘贴执行并静默拉取恶意MSI → 4. 借合法程序侧载恶意DLL部署Latrodectus窃密

## 3. 一手通报与诱骗话术原话

> Cloud Identificator: 2031

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

审慎核查任何要求通过运行框完成文档或PDF查看验证的弹窗，并在终端启用MSI安装白名单与DLL侧载行为监测。

## 5. 一手核验信源

1. [Fix the Click: Preventing the ClickFix Attack Vector - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/preventing-clickfix-attack-vector/)
2. [Intelligence Insights: June 2026 - Zscaler](https://www.zscaler.com/jp/blogs/product-insights/intelligence-insights-june-2026)
