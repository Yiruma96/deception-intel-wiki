---
title: "[事件] MysteryBot伪装更新诱授管理与无障碍权限实施覆盖与击键窃密"
category: "[高危权限诱导] Permission Inducement"
prefix: "[事件]"
hop: "Hop-58A"
region: "欧洲/全球"
date: "2018-06"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-58A"
  - "端侧界面诱骗"
---

# [事件] MysteryBot伪装更新诱授管理与无障碍权限实施覆盖与击键窃密

## 0. §四.4 界面诱骗一句话自检

> 受害者在伪装Flash播放器更新的安装与权限弹窗中被诱导授予设备管理与无障碍权限，并在打开金融应用时被叠加的假登录框与击键监听窃取网银凭据。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-58A` ｜ **活跃地区**：欧洲/全球 ｜ **时间**：`2018-06`
- **核心摘要**：MysteryBot伪装成Flash播放器诱导用户授予设备管理与无障碍权限，适配较新安卓系统机制在金融应用前台叠加伪造登录框，同时结合击键记录与压缩包勒索模块窃取凭据并胁迫受害者。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装成Flash Player更新诱骗用户下载并安装恶意APK → 2. 弹窗诱导授予设备管理与无障碍权限后隐藏图标 → 3. 绕过系统限制在目标银行应用前台弹出伪造覆盖层并记录输入 → 4. 窃取凭据与短信验证码，必要时触发文件打包勒索模块

## 3. 一手通报与诱骗话术原话

> The overlay, key logging and ransomware functionalities are novel and are explained in detail in the section here-after.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应阻止非信任安装来源应用获取设备管理与无障碍权限，并对金融应用前台的异常窗口叠加及全局输入监听实施实时拦截。

## 5. 一手核验信源

1. [MysteryBot; a new Android banking Trojan ready for Android 7 and 8 - ThreatFabric](https://www.threatfabric.com/blogs/mysterybot__a_new_android_banking_trojan_ready_for_android_7_and_8)
