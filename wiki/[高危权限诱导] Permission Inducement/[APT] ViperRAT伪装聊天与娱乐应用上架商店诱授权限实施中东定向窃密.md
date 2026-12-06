---
title: "[APT] ViperRAT伪装聊天与娱乐应用上架商店诱授权限实施中东定向窃密"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-58A"
region: "中东（以色列）"
date: "2018-04"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] ViperRAT伪装聊天与娱乐应用上架商店诱授权限实施中东定向窃密

## 0. §四.4 界面诱骗一句话自检

> 受害者在虚假社交好友推荐安装的伪装聊天或娱乐应用界面中，被正常使用与更新话术诱导授予存储、相机、麦克风与通话权限，导致照片与办公文档持续外泄。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：中东（以色列） ｜ **时间**：`2018-04`
- **核心摘要**：ViperRAT定向间谍行动通过社交工程诱使中东目标安装伪装成聊天或娱乐应用的恶意程序（含上架Google Play的假聊天应用），诱导授予敏感权限以窃取相册、文档与通信记录。

## 2. 端侧用户诱导行为链（四步法）

1. 攻击者假扮社交好友与目标建立信任并诱使下载特定聊天应用 → 2. 借助伪装聊天界面或假冒应用更新诱导授予存储、相机与录音权限 → 3. 后台评估设备信息并按需下发二阶段全功能监控载荷 → 4. 持续窃取照片、办公文档、通讯录及通话录音回传远端

## 3. 一手通报与诱骗话术原话

> We discovered two ViperRAT "chat" apps with over 1,000 combined downloads, and upon discovery, notified Google, who has since removed them from the Play Store.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

对陌生社交对象推荐的冷门聊天或娱乐应用保持高度警惕，端侧应持续审计应用后台异常调用相机、麦克风与批量外传文档行为。

## 5. 一手核验信源

1. [mAPT ViperRAT Found in Google Play - Lookout](https://www.lookout.com/threat-intelligence/article/viperrat-google-play)
