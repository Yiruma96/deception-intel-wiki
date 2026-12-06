---
title: "[事件] Klopatra伪装IPTV流媒体应用诱开无障碍并借黑屏覆盖远程盗转网银"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-63A"
region: "西班牙、意大利（欧洲）"
date: "2025-09"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] Klopatra伪装IPTV流媒体应用诱开无障碍并借黑屏覆盖远程盗转网银

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装成IPTV流媒体工具的下载器界面及应用权限弹窗中，被免费看电视与播放配置话术诱导开启未知来源安装与无障碍服务，导致木马窃取解锁PIN并在夜间拉低亮度叠加假黑屏，借隐藏VNC远程盗转网银。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：西班牙、意大利（欧洲） ｜ **时间**：`2025-09`
- **核心摘要**：2025年9月Cleafy披露针对西班牙与意大利用户的银行木马Klopatra，伪装IPTV应用诱开无障碍权限，借覆盖层窃取网银与PIN码后，在夜间以假黑屏掩护通过隐藏VNC远程盗转资金，感染超千台设备。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装IPTV流媒体应用诱导开启未知来源并释放木马 → 2. 诱导授予无障碍权限并自动卸载安全软件 → 3. 借覆盖层窃取网银凭据与设备解锁PIN码 → 4. 夜间解锁手机并叠加假黑屏通过隐藏VNC发起转账

## 3. 一手通报与诱骗话术原话

> In late August 2025, Cleafy's Threat Intelligence team discovered Klopatra, a new, highly sophisticated Android malware currently targeting banking users primarily in Spain and Italy.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对非辅助类影音应用索要无障碍权限直接拦截，并在检测到屏幕亮度被异常置零叠加全屏黑窗时立即中止后台触控注入。

## 5. 一手核验信源

1. [Cleafy: Klopatra: exposing a new Android banking trojan operation with roots in Turkey](https://www.cleafy.com/cleafy-labs/klopatra-exposing-a-new-android-banking-trojan-operation-with-roots-in-turkey)
2. [Broadcom: New Android malware Klopatra](https://www.broadcom.com/support/security-center/protection-bulletin/new-android-malware-klopatra)
