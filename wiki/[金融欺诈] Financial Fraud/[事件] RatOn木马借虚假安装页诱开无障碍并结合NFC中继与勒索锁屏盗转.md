---
title: "[事件] RatOn木马借虚假安装页诱开无障碍并结合NFC中继与勒索锁屏盗转"
category: "[金融欺诈] Financial Fraud"
prefix: "[事件]"
hop: "Hop-63A"
region: "捷克、斯洛伐克（中欧）"
date: "2025-09"
created: "2026-12-06"
tags:
  - "金融欺诈"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] RatOn木马借虚假安装页诱开无障碍并结合NFC中继与勒索锁屏盗转

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒TikTok18+等第三方下载站及应用内WebView引导界面，被安装与功能启用话术诱导开启未知来源安装、无障碍与设备管理权限，导致木马窃取网银及加密钱包凭据、触发NFC中继与自动转账，甚至弹出伪造勒索锁屏覆盖层。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：捷克、斯洛伐克（中欧） ｜ **时间**：`2025-09`
- **核心摘要**：2025年9月ThreatFabric披露中欧安卓银行木马RatOn，通过钓鱼站投递伪装安装器，借WebView诱开无障碍与设备管理权限，融合覆盖层钓鱼、自动转账ATS、NFC中继与假勒索锁屏实施复合盗刷。

## 2. 端侧用户诱导行为链（四步法）

1. 钓鱼站伪装第三方安装器诱导开启未知来源并释放载荷 → 2. WebView引导页诱骗授予无障碍与设备管理权限 → 3. 弹出银行/钱包覆盖层窃密并部署NFC中继与ATS自动转账 → 4. 触发自定义假勒索覆盖层锁屏并远程操控设备

## 3. 一手通报与诱骗话术原话

> RatOn merges traditional overlay attacks with automatic money transfers and NFC relay functionality—making it a uniquely powerful threat.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对侧载安装器连续请求未知来源安装、无障碍服务与设备管理器权限的组合行为实施强拦截，并阻断异常全屏勒索覆盖层。

## 5. 一手核验信源

1. [ThreatFabric: The Rise of RatOn: From NFC heists to remote control and ATS](https://www.threatfabric.com/blogs/the-rise-of-raton-from-nfc-heists-to-remote-control-and-ats)
2. [Broadcom: NFSkate's RatOn Android Banking Trojan](https://www.broadcom.com/support/security-center/protection-bulletin/nfskate-s-raton-android-banking-trojan)
