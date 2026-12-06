---
title: "[事件] 假Mac杀毒恐吓弹窗诱导安装Advanced Mac Cleaner与付费订阅"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2018-04"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] 假Mac杀毒恐吓弹窗诱导安装Advanced Mac Cleaner与付费订阅

## 0. §四.4 界面诱骗一句话自检

> 受害者在网页假中毒告警及桌面自动弹出的虚假全盘扫描界面中，被红字夸大的“数百项严重病毒威胁”恐吓话术诱导输入信用卡购买高价无效清理订阅。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2018-04`
- **核心摘要**：以Advanced Mac Cleaner及MacKeeper仿冒广告为代表的macOS恐吓软件，借网页假中毒告警或软件捆绑潜入桌面，每次开机弹出虚假扫描界面夸大“发现大量病毒与系统问题”，恐吓用户支付高额费用购买无效订阅。

## 2. 端侧用户诱导行为链（四步法）

1. 网页恶意广告弹出Mac感染病毒告警或随免费软件捆绑安装 → 2. 自动启动并在桌面展示虚假全盘扫描进度条 → 3. 弹出醒目红字夸大数百项严重错误与安全威胁 → 4. 恐吓诱导用户输入信用卡购买高价清理订阅服务

## 3. 一手通报与诱骗话术原话

> Warning: Critical issues and viruses detected on your Mac — pay now to fix immediately.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

浏览器与陌生桌面弹窗绝不会执行真实系统查杀，遇到夸张报毒并催促付费的清理软件应直接强制退出并卸载。

## 5. 一手核验信源

1. [PUP.Advanced Mac Cleaner - Malwarebytes Threat Alert](https://www.malwarebytes.com/blog/detections/pup-advanced-mac-cleaner)
2. [PUP.MacKeeper - Malwarebytes Threat Alert](https://www.malwarebytes.com/blog/detections/pup-mackeeper)
3. [New OSX/Shlayer Malware Variant Found Using a Dirty New Trick - Intego](https://www.intego.com/mac-security-blog/new-osxshlayer-malware-variant-found-using-a-dirty-new-trick/)
