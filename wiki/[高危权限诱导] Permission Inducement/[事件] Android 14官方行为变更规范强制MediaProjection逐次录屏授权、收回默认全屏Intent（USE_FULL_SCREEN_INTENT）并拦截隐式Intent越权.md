---
title: "[事件] Android 14官方行为变更规范强制MediaProjection逐次录屏授权、收回默认全屏Intent（USE_FULL_SCREEN_INTENT）并拦截隐式Intent越权"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-06"
hop: "Hop-141A"
ui_self_check: "Android 14起禁止复用缓存的MediaProjection录屏令牌（每次createVirtualDisplay均须重新弹用户同意框），Google Play收回非通话/闹钟App默认USE_FULL_SCREEN_INTENT锁屏全屏弹窗权限，并封堵向非导出组件发送隐式Intent。"
---

# [事件] Android 14官方行为变更规范强制MediaProjection逐次录屏授权、收回默认全屏Intent（USE_FULL_SCREEN_INTENT）并拦截隐式Intent越权

## 0. §四.4 界面诱骗一句话自检
> Android 14起禁止复用缓存的MediaProjection录屏令牌（每次createVirtualDisplay均须重新弹用户同意框），Google Play收回非通话/闹钟App默认USE_FULL_SCREEN_INTENT锁屏全屏弹窗权限，并封堵向非导出组件发送隐式Intent。

## 1. 事件摘要与核心载体
Android Developers官方《Behavior changes: Apps targeting Android 14 or higher》落地了四项直接扼制端侧权限诱导与静默控屏的核心系统防线：第一，MediaProjection单次会话强约束——禁止恶意应用缓存createScreenCaptureIntent返回的Intent或重复调用createVirtualDisplay，每次录屏会话均须重新向用户弹出显式同意框并注册Callback#onStop；第二，收回默认USE_FULL_SCREEN_INTENT（Google Play自2024年5月31日起仅保留通话与闹钟应用默认权限），压缩锁屏态全屏勒索/钓鱼覆盖弹窗滥用面；第三，禁止隐式Intent投递至非导出组件并禁止创建未指明包名的可变PendingIntent；第四，强制要求动态加载代码只读化与运行时注册广播明确声明导出标志。

## 2. 端侧交互行为链（4 阶段）
1. 早期Android录屏/VNC木马仅需诱骗用户同意一次MediaProjection弹窗，即可缓存令牌长期静默反复开启录屏，并借自动授予的USE_FULL_SCREEN_INTENT在锁屏态强弹全屏钓鱼或勒索窗 → 2. Android 14强制要求每次MediaProjection会话均须重新弹窗确认，并收回普通应用默认USE_FULL_SCREEN_INTENT权限 → 3. 攻击者被迫叠加无障碍自动点击“立即开始”或引导用户手动进入ACTION_MANAGE_APP_USE_FULL_SCREEN_INTENT设置页重新开启 → 4. 端侧检测据此可将“高频重复拉起录屏确认窗 + 无障碍自动点选”列为确定性控屏木马特征

## 3. 权威披露核心信号与界面诱骗机制
> Android 14强制要求每次MediaProjection录屏会话均须重新获得用户同意，并收回非通话/闹钟应用默认USE_FULL_SCREEN_INTENT全屏通知权限。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需监控恶意应用尝试绕过Android 14单次录屏限制、配合无障碍自动点击MediaProjection确认框或引导开启ACTION_MANAGE_APP_USE_FULL_SCREEN_INTENT的行为。

## 5. 权威一手信源
- [Behavior changes: Apps targeting Android 14 or higher - Android Developers](https://developer.android.com/about/versions/14/behavior-changes-14)
