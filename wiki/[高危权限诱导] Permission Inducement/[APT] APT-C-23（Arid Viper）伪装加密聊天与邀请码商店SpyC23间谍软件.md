---
title: "[APT] APT-C-23（Arid Viper）伪装加密聊天与邀请码商店SpyC23间谍软件"
category: "高危权限诱导"
hop: "Hop 27B"
active_period: "2012–2025"
region: "以色列军政人员及中东/巴勒斯坦记者异见人士"
target_os: "Android"
actor_type: "APT"
schema_version: v2.2
status: verified
sources_count: 2
tags:
  - APT档案
  - 高危权限诱导
  - "Hop 27B"
---

# [APT] APT-C-23（Arid Viper）伪装加密聊天与邀请码商店SpyC23间谍软件

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2012–2025 ｜ **主要波及地区**：以色列军政人员及中东/巴勒斯坦记者异见人士 ｜ **目标端侧**：Android ｜ **关联组织/家族**：APT-C-23 / Arid Viper / Desert Falcons

## 一、事件核心摘要

ESET 与 Sekoia 披露中东间谍组织 APT-C-23 在社交平台长期养号聊天后，引导目标凭专属 6 位邀请码（Coupon Code）在仿冒商店下载伪装为 Threema、Telegram、WeMessage 或 AndroidUpdate 的 `Android/SpyC23.A`，以“消息加密”等安全话术骗取通知读取、关闭 Play Protect 与录屏权限。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 长期养号建立私人信任：虚构人设在社交平台与目标连续数周普通对话破冰。
- 2. 专属邀请码仿冒商店侧载：引导凭 6 位邀请码下载伪装加密聊天 APK，同时捆绑正版 App 降警惕。
- 3. 安全加密话术骗取高危权限：以 `Messages Encryption` / `Private Video Chat` 为名诱骗授予通知监听与录屏权限。
- 4. 隐藏图标静默窃密：隐藏桌面图标回连 C2，窃取文档图片、卸载指定应用并提取安装包。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 伪装名：AndroidUpdate、Threema、Telegram、WeMessage；载荷：`Android/SpyC23.A`。

## 四、一手权威报告逐字原话

> Under the guise of “Messages Encryption”, the app requests permission to read the user's notifications.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- 3B Agent: 识别以“开启消息加密/私密视频”诱导授予 `NotificationListener` 与关闭 Play Protect 的权限欺骗界面。

## 六、一手权威信源

- [APT-C-23 group evolves its Android spyware - ESET](https://www.eset.com/blog/en/research/aptc23-group-evolves-its-android-spyware/)
- [AridViper (APT-C-23) Threat Actor Profile - Sekoia](https://www.sekoia.com/glossary/aridviper)
