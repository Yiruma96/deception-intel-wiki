---
title: "[事件] LianSpy诱导开启通知监听消除后台服务提醒并向系统icon_blacklist追加cast抹除投屏状态栏图标案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "俄语区与全球"
date: "2024-08"
hop: "Hop-99A"
ui_self_check: "目标用户安装伪装系统服务或日常工具的应用并按引导开启通知访问权与屏幕录制授权后，不仅状态栏里原本必现的“正在投屏（cast）”隐私警示图标被彻底隐藏，连后台常驻监控服务产生的系统通知也被实时吞噬。"
---

# [事件] LianSpy诱导开启通知监听消除后台服务提醒并向系统icon_blacklist追加cast抹除投屏状态栏图标案

## 0. §四.4 界面诱骗一句话自检
> 目标用户安装伪装系统服务或日常工具的应用并按引导开启通知访问权与屏幕录制授权后，不仅状态栏里原本必现的“正在投屏（cast）”隐私警示图标被彻底隐藏，连后台常驻监控服务产生的系统通知也被实时吞噬。

## 1. 事件摘要与核心载体
Kaspersky GReAT在对长期潜伏三年余的Android定向间谍软件LianSpy逆向剖析中，揭示了其利用多权限协同实现“无痕MediaProjection录屏”的高超反察觉手法：自Android 10强制前台服务通知及Android状态栏强制显示`cast`（屏幕投射）小图标以来，常规录屏木马极易被机主一眼看穿；LianSpy在诱导受害者授予屏幕捕获（`MediaProjection`）、悬浮窗与通知使用权（`NotificationListenerService`）后，一方面利用`NotificationListenerService`实时拦截并静默消除自身调用后台服务时触发的状态栏提醒，另一方面在持有高特权配置能力时向Android系统安全设置参数`icon_blacklist`追加`cast`键值——直接从系统UI层面屏蔽状态栏投屏指示图标，在用户打开即时通讯软件时悄无声息录屏经Yandex Disk外传。

## 2. 端侧交互行为链（4 阶段）
1. 伪装成系统级组件或热门金融生活工具，在初始化流程诱导目标授予悬浮窗、通知访问权与MediaProjection录屏授权 → 2. 启动`NotificationListenerService`守护监听，第一时间自动拦截清除自身后台采集服务触发的系统状态栏常驻通知 → 3. 修改Android系统安全设置项`icon_blacklist`写入`cast`字段，强制禁止SystemUI在顶部状态栏渲染投屏隐私图标 → 4. 后台持续检测即时通讯应用切至前台事件，在零状态栏图标与零通知提示下静默录制聊天画面上传至云盘C2

## 3. 权威披露原话与界面诱骗信号
> Kaspersky Securelist技术报告披露，LianSpy为彻底掩盖MediaProjection录屏痕迹，不仅利用用户授予的NotificationListenerService隐藏后台服务引发的通知，更通过向Android安全设置参数icon_blacklist追加cast键值阻止投屏图标在状态栏显示。

## 4. 3B Agent 端侧防御与检测要点
在系统与HSDR层对`Settings.Secure`中的`icon_blacklist`实施强写保护，严禁任何进程向黑名单写入`cast`、`location`、`camera`或`microphone`隐私指示器键名，并阻断`NotificationListenerService`静默取消系统级前台隐私提醒。

## 5. 权威一手信源
- [LianSpy Android Spyware Hiding Cast Icon via icon_blacklist & NotificationListenerService - Securelist](https://securelist.com/lianspy-android-spyware/113253/)
