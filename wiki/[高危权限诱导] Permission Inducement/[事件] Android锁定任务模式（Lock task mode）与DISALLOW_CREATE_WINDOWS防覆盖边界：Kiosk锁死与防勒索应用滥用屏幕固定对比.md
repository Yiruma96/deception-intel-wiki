---
title: "[事件] Android锁定任务模式（Lock task mode）与DISALLOW_CREATE_WINDOWS防覆盖边界：Kiosk锁死与防勒索应用滥用屏幕固定对比"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-150A"
ui_self_check: "Android Enterprise锁定任务模式规范明确受管DPC白名单应用可隐藏状态栏、主页键、通知与长按电源关机框并通过DISALLOW_CREATE_WINDOWS屏蔽第三方悬浮窗，同时区分普通应用仅能触发用户可随时退出的“固定屏幕”。"
---

# [事件] Android锁定任务模式（Lock task mode）与DISALLOW_CREATE_WINDOWS防覆盖边界：Kiosk锁死与防勒索应用滥用屏幕固定对比

## 0. §四.4 界面诱骗一句话自检
> Android Enterprise锁定任务模式规范明确受管DPC白名单应用可隐藏状态栏、主页键、通知与长按电源关机框并通过DISALLOW_CREATE_WINDOWS屏蔽第三方悬浮窗，同时区分普通应用仅能触发用户可随时退出的“固定屏幕”。

## 1. 事件摘要与核心载体
Android Enterprise官方《锁定任务模式（Lock task mode）》清晰区分了两种极易被混淆的沉浸锁屏机制：一是面向普通应用的“固定屏幕（Screen pinning）”，即便恶意软件诱骗用户确认固定屏幕，用户仍可随时通过系统组合手势/按键退出；二是仅对DPC白名单开放的真正“锁定任务模式”，开启后隐藏通知、主页与概览键、停用锁屏甚至屏蔽长按电源关机对话框（LOCK_TASK_FEATURE_NONE），并可叠加DISALLOW_CREATE_WINDOWS彻底屏蔽其他应用悬浮窗。这既说明正规自助/金融终端如何借DISALLOW_CREATE_WINDOWS抵御覆盖层木马，也警示一旦设备被诱骗纳入流氓DPC将面临连关机都受阻的深度锁机勒索。

## 2. 端侧交互行为链（4 阶段）
1. 勒索木马在未获DPC权限的普通手机上常调用startLockTask()触发“屏幕固定”系统确认窗，诱骗用户点击“知道了/固定”制造假锁机恐慌 → 2. 若手机更不幸被诱骗注册为流氓Device Owner并加入锁定任务白名单，恶意Kiosk即可调用LOCK_TASK_FEATURE_NONE隐藏主页、通知与电源关机菜单 → 3. 受害者陷入无法返回桌面、无法查收预警短信甚至无法正常关机的完全隔离勒索态 → 4. 端侧防线需拦截非受管应用异常诱导确认屏幕固定，并严防个人机注册未知Device Owner

## 3. 权威披露核心信号与界面诱骗机制
> Android锁定任务模式在DPC白名单下可隐藏主页键、通知与电源菜单并借DISALLOW_CREATE_WINDOWS屏蔽叠加层，须严防流氓DPC将其武器化为深度锁机勒索。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应审查普通消费端应用调用startLockTask()的异常企图；HSDR在用户遭遇未知应用拉起屏幕固定确认窗时应明确提示退出手势与勒索风险。

## 5. 权威一手信源
- [锁定任务模式 | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices/lock-task-mode?hl=zh-cn)
