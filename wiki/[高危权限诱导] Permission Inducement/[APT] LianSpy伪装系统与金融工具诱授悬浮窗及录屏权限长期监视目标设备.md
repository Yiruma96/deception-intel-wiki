---
title: "[APT] LianSpy伪装系统与金融工具诱授悬浮窗及录屏权限长期监视目标设备"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-63A"
region: "俄罗斯"
date: "2024-08"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-63A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] LianSpy伪装系统与金融工具诱授悬浮窗及录屏权限长期监视目标设备

## 0. §四.4 界面诱骗一句话自检

> 受害者安装伪装成系统组件或金融服务工具的恶意应用后，在启动界面被引导授予通讯录、通话记录、悬浮窗与屏幕录制权限，导致木马隐藏图标并借Yandex Disk长期回传即时通讯录屏与用户文件。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-63A` ｜ **活跃地区**：俄罗斯 ｜ **时间**：`2024-08`
- **核心摘要**：2024年8月卡巴斯基披露自2021年起活跃于俄罗斯的安卓间谍软件LianSpy，伪装系统及金融应用诱授通讯录、通话、悬浮窗与录屏权限，随后隐藏图标并借Yandex Disk作为C2长期窃取聊天录屏与文件。

## 2. 端侧用户诱导行为链（四步法）

1. 伪装系统应用或金融服务工具诱骗目标用户安装 → 2. 启动时主动请求通讯录、通话记录、悬浮窗及录屏权限 → 3. 隐藏桌面图标并尝试抑制系统状态栏敏感调用提醒 → 4. 借Yandex Disk云盘持续回传通讯应用录屏与通话记录

## 3. 一手通报与诱骗话术原话

> Upon launching, the malware checks if it has the necessary permissions to read contacts and call-logs, and use overlays.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应对仿冒系统或金融名称的非官方应用请求悬浮窗与录屏权限实施强阻断，并定期审计后台隐藏图标的高权限应用。

## 5. 一手核验信源

1. [Kaspersky Securelist: LianSpy: Android spyware leveraging Yandex Disk as C2](https://securelist.com/lianspy-android-spyware/113253/)
2. [Kaspersky Official Blog: New LianSpy spyware targets Android smartphones](https://www.kaspersky.com/blog/new-spy-for-android-smartphones-lianspy/51923/)
