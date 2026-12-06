---
title: "[事件] SoumniBot借清单畸形混淆伪装应用诱授权限窃取韩国银行证书与短信"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-63A"
region: "韩国"
date: "2024-04"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] SoumniBot借清单畸形混淆伪装应用诱授权限窃取韩国银行证书与短信

## 0. §四.4 界面诱骗一句话自检

> 受害者安装伪装应用并在首次启动界面被引导授予短信、通讯录及存储等敏感权限后，木马随即弹出“应用不可用将被移除”的虚假提示并隐藏桌面图标，在后台持续窃取韩国网银数字证书、短信与联系人数据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：韩国 ｜ **时间**：`2024-04`
- **核心摘要**：2024年4月卡巴斯基披露针对韩国用户的安卓银行木马SoumniBot，利用畸形压缩与清单大小混淆规避静态分析，诱授权限后弹窗谎称应用不可用并隐藏图标，后台窃取短信、通讯录、照片及网银数字证书。

## 2. 端侧用户诱导行为链（四步法）

1. 构造畸形AndroidManifest混淆APK规避分析并诱骗安装 → 2. 启动后请求短信、通讯录及文件访问等高危权限 → 3. 弹出“应用不可用即将移除”虚假通知并隐藏桌面图标 → 4. 后台持续窃取韩国网银数字证书、短信与照片回传

## 3. 一手通报与诱骗话术原话

> That said, we recently discovered a new banker, SoumniBot, which targets Korean users and is notable for an unconventional approach to evading analysis and detection, namely obfuscation of the Android manifest.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧安装器应拦截Manifest压缩方法或字段长度异常的畸形APK，并对刚获权限即隐藏图标的后台读取证书行为告警。

## 5. 一手核验信源

1. [Kaspersky Securelist: Analysis of the SoumniBot Android banker](https://securelist.com/soumnibot-android-banker-obfuscates-app-manifest/112334/)
2. [Kaspersky Securelist: Android malware and unwanted software statistics for Q1 2024](https://securelist.com/it-threat-evolution-q1-2024-mobile-statistics/112750/)
