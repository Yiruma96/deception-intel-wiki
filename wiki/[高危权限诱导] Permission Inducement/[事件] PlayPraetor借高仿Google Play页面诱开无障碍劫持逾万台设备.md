---
title: "[事件] PlayPraetor借高仿Google Play页面诱开无障碍劫持逾万台设备"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-63A"
region: "葡萄牙、西班牙、法国、摩洛哥、秘鲁、中国香港等"
date: "2025-07"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
---

# [事件] PlayPraetor借高仿Google Play页面诱开无障碍劫持逾万台设备

## 0. §四.4 界面诱骗一句话自检

> 受害者在通过广告或短信跳转的高仿Google Play商店下载页及恶意应用引导界面，被正常应用更新或安装话术诱导侧载APK并开启无障碍权限，导致攻击者借覆盖层窃取近200款网银与加密钱包凭据并实时接管设备。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：葡萄牙、西班牙、法国、摩洛哥、秘鲁、中国香港等 ｜ **时间**：`2025-07`
- **核心摘要**：2025年7月Cleafy披露大规模安卓远控木马PlayPraetor，依托数千个高仿Google Play钓鱼页诱装，滥用无障碍服务向近200款网银与加密钱包投递覆盖层，已感染全球逾11,000台设备。

## 2. 端侧用户诱导行为链（四步法）

1. 借社交媒体广告与短信引流至高仿Google Play下载页 → 2. 诱导受害者侧载恶意APK或伪装PWA应用 → 3. 引导开启无障碍服务建立持久化与远控通道 → 4. 在网银与钱包前台弹出钓鱼覆盖层实施端侧欺诈

## 3. 一手通报与诱骗话术原话

> It deploys overlay attacks against a globally distributed target list of nearly 200 banking apps and cryptocurrency wallets.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧浏览器应识别非官方域名仿冒应用商店的APK下载行为，并在新装侧载应用请求无障碍服务时强制二次风险核验。

## 5. 一手核验信源

1. [Cleafy: PlayPraetor's evolving threat: How Chinese-speaking actors globally scale an Android RAT](https://www.cleafy.com/cleafy-labs/playpraetors-evolving-threat-how-chinese-speaking-actors-globally-scale-an-android-rat)
