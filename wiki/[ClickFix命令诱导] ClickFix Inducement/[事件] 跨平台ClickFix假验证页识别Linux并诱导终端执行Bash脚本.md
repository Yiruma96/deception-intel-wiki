---
title: "[事件] 跨平台ClickFix假验证页识别Linux并诱导终端执行Bash脚本"
category: "[ClickFix命令诱导] ClickFix Inducement"
prefix: "[事件]"
hop: "Hop-63B"
region: "全球"
date: "2025-05"
created: "2026-12-06"
tags:
  - "ClickFix命令诱导"
  - "Hop-63B"
  - "端侧界面诱骗"
---

# [事件] 跨平台ClickFix假验证页识别Linux并诱导终端执行Bash脚本

## 0. §四.4 界面诱骗一句话自检

> Linux桌面用户在网页假人机验证界面，被按系统环境定制的核验步骤诱导打开本地终端并粘贴执行恶意Bash脚本，导致主机被植入远控或窃密负载。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63B` ｜ **活跃地区**：全球 ｜ **时间**：`2025-05`
- **核心摘要**：2025年5月BleepingComputer披露黑客开始在野测试针对Linux的跨平台ClickFix页面，根据浏览器指纹切换指引，诱导用户在Linux终端粘贴执行Bash下载脚本完成系统入侵。

## 2. 端侧用户诱导行为链（四步法）

1. 浏览器访问恶意诱饵页并被识别为Linux系统 → 2. 展示定制假人机验证与终端操作指引 → 3. 诱骗用户打开终端粘贴剪贴板Bash命令 → 4. 远程拉取并执行恶意脚本植入后门与信息窃取模块

## 3. 一手通报与诱骗话术原话

> Verify you are human by opening Terminal and pasting the verification command.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

为桌面浏览器启用剪贴板写入限制与粘贴防护，并谨记任何网页验证均无需在Linux终端运行外部Shell脚本。

## 5. 一手核验信源

1. [Hackers now testing ClickFix attacks against Linux targets - BleepingComputer (via IIJ IIR Vol.69)](https://www.bleepingcomputer.com/news/security/hackers-now-testing-clickfix-attacks-against-linux-targets/)
2. [AUSCERT Week in Review for 16th May 2025](https://auscert.org.au/week-in-review/auscert-week-in-review-for-16th-may-2025/)
