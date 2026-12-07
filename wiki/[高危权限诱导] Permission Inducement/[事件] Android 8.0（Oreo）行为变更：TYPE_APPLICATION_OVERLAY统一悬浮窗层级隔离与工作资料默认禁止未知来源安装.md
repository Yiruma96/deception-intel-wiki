---
title: "[事件] Android 8.0（Oreo）行为变更：TYPE_APPLICATION_OVERLAY统一悬浮窗层级隔离与工作资料默认禁止未知来源安装"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-05"
hop: "Hop-145A"
ui_self_check: "Android 8.0行为变更规范以TYPE_APPLICATION_OVERLAY取代旧版TYPE_SYSTEM_ALERT等系统级悬浮窗类型以确保悬浮窗永远位于关键系统窗口之下，并默认对托管工作资料启用DISALLOW_INSTALL_UNKNOWN_SOURCES。"
---

# [事件] Android 8.0（Oreo）行为变更：TYPE_APPLICATION_OVERLAY统一悬浮窗层级隔离与工作资料默认禁止未知来源安装

## 0. §四.4 界面诱骗一句话自检
> Android 8.0行为变更规范以TYPE_APPLICATION_OVERLAY取代旧版TYPE_SYSTEM_ALERT等系统级悬浮窗类型以确保悬浮窗永远位于关键系统窗口之下，并默认对托管工作资料启用DISALLOW_INSTALL_UNKNOWN_SOURCES。

## 1. 事件摘要与核心载体
Android Developers官方《Android 8.0 Behavior Changes》确立了现代Android悬浮窗层级隔离与应用级未知来源管控的起点：第一，针对目标为API 26+的应用废弃TYPE_SYSTEM_ALERT、TYPE_PHONE等可直接遮挡状态栏与系统权限框的旧式窗口类型，强制改用TYPE_APPLICATION_OVERLAY，使普通悬浮窗始终渲染在状态栏、输入法与关键系统警告窗之下并附带持续通知提醒；第二，在工作资料（Managed Profiles）中默认开启DISALLOW_INSTALL_UNKNOWN_SOURCES用户限制，阻断钓鱼链接在企业工作区直接诱导侧载恶意APK。

## 2. 端侧交互行为链（4 阶段）
1. 早期Android悬浮窗木马滥用TYPE_SYSTEM_ALERT等高Z-order窗口直接盖住系统权限审批按钮实施盲点劫持 → 2. Android 8.0强制收束至TYPE_APPLICATION_OVERLAY并将其层级压至关键系统窗口下方，同时对工作资料默认封禁未知来源安装 → 3. 攻击者被迫演化出非全遮挡式“边缘高亮/箭头提示+社工话术”诱导用户自行点击系统按钮，或诱导受害者切回个人空间侧载恶意APK → 4. 端侧page-tagger应识别利用TYPE_APPLICATION_OVERLAY在系统设置页边缘悬浮“点击这里开启安全服务”箭头浮标的引导型欺骗

## 3. 权威披露核心信号与界面诱骗机制
> Android 8.0以TYPE_APPLICATION_OVERLAY将第三方悬浮窗压至关键系统窗口之下，并对工作资料默认开启DISALLOW_INSTALL_UNKNOWN_SOURCES。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需检测第三方应用在系统权限审批或无障碍设置页存活期间叠加TYPE_APPLICATION_OVERLAY引导浮标，并阻断通过视觉误导诱导用户点击系统确认键的行为。

## 5. 权威一手信源
- [Android 8.0 Behavior Changes - Android Developers](https://developer.android.com/about/versions/oreo/android-8.0-changes)
