---
title: "[事件] Android 9（API 28）全体与目标应用安全变更（2026-03更新）：后台闲置禁麦与禁摄、默认禁明文TLS与前台服务显式权限基线"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-03"
hop: "Hop-143A"
ui_self_check: "2026年3月更新的Android 9全体与目标应用变更规范确立了后台闲置应用禁访麦克风/摄像头/传感器、前台服务必须声明FOREGROUND_SERVICE、默认启用网络TLS禁明文及遵循系统Private DNS的演进基线。"
---

# [事件] Android 9（API 28）全体与目标应用安全变更（2026-03更新）：后台闲置禁麦与禁摄、默认禁明文TLS与前台服务显式权限基线

## 0. §四.4 界面诱骗一句话自检
> 2026年3月更新的Android 9全体与目标应用变更规范确立了后台闲置应用禁访麦克风/摄像头/传感器、前台服务必须声明FOREGROUND_SERVICE、默认启用网络TLS禁明文及遵循系统Private DNS的演进基线。

## 1. 事件摘要与核心载体
综合Android Developers于2026年3月更新的《Behavior changes: apps targeting API level 28+》与《Behavior changes: all apps（Android 9）》：全体应用层面，Android 9限制后台处于闲置状态的应用访问麦克风、摄像头与传感器，封堵早期间谍软件熄屏静默录音/偷拍路径，并强化VPN网络能力上报与FLAG_ACTIVITY_NEW_TASK约束；目标应用层面，强制使用前台服务必须声明FOREGROUND_SERVICE权限、默认将isCleartextTrafficPermitted()设为false强制TLS、废弃Build.SERIAL明文读取，并要求应用遵循系统级Private DNS（DNS-over-TLS），直接迫使间谍软件转向借无障碍保活或伪装常驻前台服务通知以维持后台传感器窃听。

## 2. 端侧交互行为链（4 阶段）
1. 传统间谍软件在后台静默开启麦克风与摄像头窃听，并通过明文HTTP或自建未加密DNS通道回传窃取数据 → 2. Android 9强制阻断闲置后台应用的麦/摄/传感器访问，并默认关闭明文流量、要求前台服务显式声明FOREGROUND_SERVICE → 3. 恶意软件随之改以“系统更新/电池优化/安全守护”常驻通知伪装前台服务保活，或诱导用户关闭电池优化并授予无障碍服务绕过后台闲置限制 → 4. 端侧防线需对伪装系统服务文案的常驻前台通知叠加音频/录屏权限调用实施异常关联

## 3. 权威披露核心信号与界面诱骗机制
> Android 9限制后台闲置应用访问麦克风与摄像头并默认开启TLS与前台服务约束，促使间谍木马广泛采用伪装系统常驻前台通知保活。

## 4. 3B Agent 端侧防御与检测要点
端侧page-tagger与HSDR应联合识别使用“系统服务/安全防护/同步中”等伪装文案的侧载前台服务通知，并对其伴随的麦克风、摄像头或录屏调用触发告警。

## 5. 权威一手信源
- [Behavior changes: apps targeting API level 28+ - Android Developers](https://developer.android.com/about/versions/pie/android-9.0-changes-28)
- [Behavior changes: all apps (Android 9) - Android Developers](https://developer.android.com/about/versions/pie/android-9.0-changes-all)
