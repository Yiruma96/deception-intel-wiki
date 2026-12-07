---
title: "[事件] Android 15官方行为变更规范封堵BOOT_COMPLETED自启录屏与通话前台服务并收紧SYSTEM_ALERT_WINDOW后台拉起豁免"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-131A"
ui_self_check: "Android 15起禁止BOOT_COMPLETED开机广播接收器自启mediaProjection、camera、microphone与phoneCall前台服务，且持有SYSTEM_ALERT_WINDOW的应用必须先展示可见TYPE_APPLICATION_OVERLAY悬浮窗方可从后台启动前台服务。"
---

# [事件] Android 15官方行为变更规范封堵BOOT_COMPLETED自启录屏与通话前台服务并收紧SYSTEM_ALERT_WINDOW后台拉起豁免

## 0. §四.4 界面诱骗一句话自检
> Android 15起禁止BOOT_COMPLETED开机广播接收器自启mediaProjection、camera、microphone与phoneCall前台服务，且持有SYSTEM_ALERT_WINDOW的应用必须先展示可见TYPE_APPLICATION_OVERLAY悬浮窗方可从后台启动前台服务。

## 1. 事件摘要与核心载体
Android Developers官方《行为变更：以Android 15或更高版本为目标平台的应用》（2026年12月更新）在后台持久化与权限诱导对抗侧落地两项关键硬约束：第一，全面禁止BOOT_COMPLETED开机广播接收器拉起mediaProjection、camera、microphone、phoneCall及dataSync类型前台服务（违者抛出ForegroundServiceStartNotAllowedException），直接切断间谍与控屏木马重启静默恢复录屏/窃听的通道；第二，大幅收紧持有SYSTEM_ALERT_WINDOW悬浮窗权限的后台启动前台服务豁免——应用必须在启动前台服务前先拉起并保持一个可见的TYPE_APPLICATION_OVERLAY窗口，迫使隐蔽后台驻留木马暴露可见UI痕迹。

## 2. 端侧交互行为链（4 阶段）
1. 传统间谍与银行木马在重启后依赖BOOT_COMPLETED广播自动拉起mediaProjection录屏或microphone窃听前台服务 → 2. Android 15拦截此类开机静默启动并抛出ForegroundServiceStartNotAllowedException → 3. 同时收紧SYSTEM_ALERT_WINDOW后台豁免，强制要求先展示可见TYPE_APPLICATION_OVERLAY窗口 → 4. 倒逼攻击者构造伪装“系统更新/加载中”可见悬浮窗或诱导用户手动重新打开App以延续控屏链路

## 3. 权威披露核心信号与界面诱骗机制
> Android 15禁止BOOT_COMPLETED自启mediaProjection与microphone前台服务，并要求持SYSTEM_ALERT_WINDOW应用先展示可见TYPE_APPLICATION_OVERLAY窗口方可后台拉起前台服务。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR应将开机后尝试启动录屏/麦克风前台服务或频繁闪现极小尺寸可见TYPE_APPLICATION_OVERLAY窗口以绕过Android 15后台豁免检查的应用列为高危持久化木马信号。

## 5. 权威一手信源
- [行为变更：以Android 15或更高版本为目标平台的应用 - Android Developers](https://developer.android.com/about/versions/15/behavior-changes-15?hl=zh-cn)
