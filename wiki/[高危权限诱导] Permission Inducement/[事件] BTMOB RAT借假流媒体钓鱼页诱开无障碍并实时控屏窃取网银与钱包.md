---
title: "[事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-63A"
region: "土耳其、拉美（阿根廷等）及全球"
date: "2025-02"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] BTMOB RAT借假流媒体钓鱼页诱开无障碍并实时控屏窃取网银与钱包

## 0. §四.4 界面诱骗一句话自检

> 受害者在仿冒iNat TV流媒体平台、虚假挖矿或税务政务应用的钓鱼网页下载恶意APK，并在应用引导界面被话术诱导开启无障碍权限，导致攻击者借WebSocket实时控屏、解锁设备并注入覆盖层窃取网银与加密钱包凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：土耳其、拉美（阿根廷等）及全球 ｜ **时间**：`2025-02`
- **核心摘要**：2025年2月Cyble披露恶意软件即服务安卓远控BTMOB RAT，借假流媒体、挖矿及政务钓鱼页诱装，滥用无障碍服务实现设备解锁、键盘记录与覆盖层注入，经WebSocket实时控屏窃取网银与加密资产。

## 2. 端侧用户诱导行为链（四步法）

1. 仿冒流媒体或税务政务钓鱼页诱导下载恶意APK → 2. 应用内界面话术诱骗用户开启Android无障碍服务 → 3. 建立WebSocket远控通道实现实时屏幕共享与键盘记录 → 4. 借无障碍解锁设备并注入网页覆盖层窃取网银与钱包凭据

## 3. 一手通报与诱骗话术原话

> The malware abuses Android's Accessibility Service to unlock devices, log keystrokes, and automate credential theft through injections.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应在钓鱼网站下载的未知APK请求无障碍与屏幕共享权限时自动拦截，并阻断异常WebSocket后台控屏行为。

## 5. 一手核验信源

1. [Cyble: BTMOB RAT: Newly Discovered Android Malware Spreading via Phishing Sites](https://cyble.com/blog/btmob-rat-newly-discovered-android-malware/)
2. [ESET: BTMOB: A stealthy RAT burrowing deep into Android devices](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/btmob-stealthy-rat-burrowing-deep-android-devices/)
