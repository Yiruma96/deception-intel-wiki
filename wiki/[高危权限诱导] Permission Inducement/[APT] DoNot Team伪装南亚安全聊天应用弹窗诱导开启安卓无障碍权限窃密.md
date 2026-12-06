---
title: "[APT] DoNot Team伪装南亚安全聊天应用弹窗诱导开启安卓无障碍权限窃密"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-66B"
region: "南亚 / 印度 / 巴基斯坦"
date: "2025-01"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-66B"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] DoNot Team伪装南亚安全聊天应用弹窗诱导开启安卓无障碍权限窃密

## 0. §四.4 界面诱骗一句话自检

> 受害者在安装伪装为南亚安全聊天工具的安卓应用并点击“开始聊天”后的引导弹窗界面中，被“开启无障碍服务以正常使用聊天功能”话术诱导，在系统设置中授予无障碍与通讯录等高危权限。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-66B` ｜ **活跃地区**：南亚 / 印度 / 巴基斯坦 ｜ **时间**：`2025-01`
- **核心摘要**：DoNot Team伪造Tanzeem等南亚安全聊天安卓应用诱导安装，用户点击“开始聊天”后弹窗要求开启无障碍权限，授权后隐藏桌面图标并持续窃取WhatsApp等通讯内容与定位数据。

## 2. 端侧用户诱导行为链（四步法）

1. 通过定向社工或仿冒页面诱骗南亚目标安装伪装安全聊天的安卓APK → 2. 受害者打开应用点击“START CHAT”触发高危权限引导弹窗 → 3. 按弹窗指引跳转系统设置开启无障碍服务并授予通讯录及通话记录权限 → 4. 应用隐藏桌面图标并借无障碍服务持续窃取WhatsApp/Telegram消息与定位

## 3. 一手通报与诱骗话术原话

> Please turn on Accessibility access for the app to start chatting.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

禁止侧载来源不明的聊天类APK，对任何非辅助工具却索要系统无障碍服务的权限弹窗立即拒绝并卸载。

## 5. 一手核验信源

1. [CYFIRMA: Android Malware in DoNot APT Operations](https://www.cyfirma.com/research/android-malware-in-donot-apt-operations/)
2. [Cyble: DoNot APT Group Delivers A Spyware Variant Of Chat App](https://cyble.com/blog/donot-apt-group-delivers-a-spyware-variant-of-chat-app/)
3. [Cyble: DoNot APT expands its arsenal to spy on victim's VoIP calls](https://cyble.com/blog/donot-apt-expands-its-arsenal-to-spy-on-victims-voip-calls/)

---

### 实测在野样本逆向剖析（直接挂载）

- [`[sample] DoNot_com.system.android.updater_cf590127.md`](./samples/%5Bsample%5D%20DoNot_com.system.android.updater_cf590127.md) — APT-C-35 实测样本（源码全明文 + 真机 UTG：零应用内诱导、不调用 `ACTION_ACCESSIBILITY_SETTINGS`、冷启动即自禁组件并广播卸载 `"ServiceUpdate"` 图标隐身、仅凭仿冒 `Google Play Service` 系统条目实现静默 `TYPE_VIEW_TEXT_CHANGED` 键盘记录）
- [`[sample] DoNot_sops.system.android.updater_f9a6a5e8.md`](./samples/%5Bsample%5D%20DoNot_sops.system.android.updater_f9a6a5e8.md) — APT-C-35 主动弹窗分支实测（源码全明文 + 真机 UTG：与 `cf590127` 同源 `.nine.ninere` 键盘记录，新增 `setCancelable(false)` 催权弹窗 + 底层「`Your Device is not Supported / Application is now Uninstalling`」假卸载自隐身障眼法）
