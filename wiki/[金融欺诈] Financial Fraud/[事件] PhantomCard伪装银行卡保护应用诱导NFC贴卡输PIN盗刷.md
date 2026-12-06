---
title: "[事件] PhantomCard伪装银行卡保护应用诱导NFC贴卡输PIN盗刷"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-63A"
region: "巴西"
date: "2025-08"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] PhantomCard伪装银行卡保护应用诱导NFC贴卡输PIN盗刷

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒Google Play的银行卡保护应用落地页及应用内贴卡验证界面，被“银行卡安全保护”话术诱导安装木马并将实体银行卡贴近手机背面NFC区域同时输入PIN码，导致卡片数据被实时中继至攻击者设备完成异地POS盗刷。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：巴西 ｜ **时间**：`2025-08`
- **核心摘要**：2025年8月ThreatFabric披露巴西NFC中继木马PhantomCard，伪装成银行卡保护应用，通过高仿Google Play页诱装后，在界面引导受害者贴卡并输入PIN，将NFC数据实时中继至欺诈终端盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 仿冒Google Play银行卡保护应用页面诱骗下载APK → 2. 界面提示开启卡片保护并引导输入银行卡PIN → 3. 要求将实体银行卡贴近手机背面NFC感应区 → 4. 实时中继NFC数据至攻击者设备完成异地盗刷

## 3. 一手通报与诱骗话术原话

> PhantomCard is delivered via fake "Google Play" web-pages mimicking apps for "card protection".

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧在非官方金融应用前台出现“贴卡验证”或索要银行卡PIN界面且同时调用NFC读卡接口时，应立即弹窗阻断并提示NFC中继盗刷风险。

## 5. 一手核验信源

1. [ThreatFabric: PhantomCard: New NFC-driven Android malware emerging in Brazil](https://www.threatfabric.com/blogs/phantomcard-new-nfc-driven-android-malware-emerging-in-brazil)
