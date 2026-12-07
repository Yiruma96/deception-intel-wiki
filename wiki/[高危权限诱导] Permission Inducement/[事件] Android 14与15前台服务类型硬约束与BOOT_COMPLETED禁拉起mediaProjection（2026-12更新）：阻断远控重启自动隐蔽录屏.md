---
title: "[事件] Android 14与15前台服务类型硬约束与BOOT_COMPLETED禁拉起mediaProjection（2026-12更新）：阻断远控重启自动隐蔽录屏"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-149A"
ui_self_check: "2026年12月4日更新的Android前台服务类型规范强制声明FOREGROUND_SERVICE_MEDIA_PROJECTION并须先经createScreenCaptureIntent()获批，且Android 15+彻底禁止从BOOT_COMPLETED广播拉起录屏前台服务，封堵远控木马重启后自动恢复录屏。"
---

# [事件] Android 14与15前台服务类型硬约束与BOOT_COMPLETED禁拉起mediaProjection（2026-12更新）：阻断远控重启自动隐蔽录屏

## 0. §四.4 界面诱骗一句话自检
> 2026年12月4日更新的Android前台服务类型规范强制声明FOREGROUND_SERVICE_MEDIA_PROJECTION并须先经createScreenCaptureIntent()获批，且Android 15+彻底禁止从BOOT_COMPLETED广播拉起录屏前台服务，封堵远控木马重启后自动恢复录屏。

## 1. 事件摘要与核心载体
综合Android Developers官方《Foreground service types》（2026年12月4日更新）与《Foreground service types are required》（2026年9月21日更新）：Android 14+强制所有前台服务在清单声明精确类型与对应权限（如FOREGROUND_SERVICE_MEDIA_PROJECTION、microphone、camera、specialUse，缺失即抛MissingForegroundServiceTypeException）；针对录屏控屏，运行时必须先调用createScreenCaptureIntent()获用户显式确认方可启动mediaProjection前台服务，且Android 15+明确禁止BOOT_COMPLETED开机广播接收器启动mediaProjection前台服务，迫使远控木马在受害者重启手机后不得不再次编造假客服理由重新诱导录屏授权。

## 2. 端侧交互行为链（4 阶段）
1. 早期Android远控与间谍木马试图在手机重启收到BOOT_COMPLETED后静默拉起前台服务恢复屏幕捕获或录音 → 2. Android 14/15强制声明精确前台服务类型、校验运行时createScreenCaptureIntent()前置授权，并禁止BOOT_COMPLETED拉起mediaProjection前台服务 → 3. 攻击者被迫在木马中滥用specialUse类型蒙混保活，并在检测到重启失权后通过恐吓通知或假客服回拨再次诱导受害者点击“立即开始共享屏幕” → 4. 端侧SG应严审侧载应用声明FOREGROUND_SERVICE_MEDIA_PROJECTION与specialUse并监控重启后反复诱导录屏的行为

## 3. 权威披露核心信号与界面诱骗机制
> Android 15+彻底禁止BOOT_COMPLETED广播拉起mediaProjection前台服务且强制createScreenCaptureIntent前置授权，阻断远控木马重启自动恢复录屏。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应对非会议/非录屏工具类侧载APK声明FOREGROUND_SERVICE_MEDIA_PROJECTION或滥用specialUse前台服务触发高危告警。

## 5. 权威一手信源
- [Foreground service types | Background work - Android Developers](https://developer.android.com/develop/background-work/services/fgs/service-types)
- [Foreground service types are required - Android Developers](https://developer.android.com/about/versions/14/changes/fgs-types-required)
