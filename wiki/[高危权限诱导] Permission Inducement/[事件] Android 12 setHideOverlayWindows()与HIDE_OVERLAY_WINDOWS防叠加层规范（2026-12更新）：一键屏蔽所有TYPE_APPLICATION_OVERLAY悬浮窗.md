---
title: "[事件] Android 12 setHideOverlayWindows()与HIDE_OVERLAY_WINDOWS防叠加层规范（2026-12更新）：一键屏蔽所有TYPE_APPLICATION_OVERLAY悬浮窗"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-152A"
ui_self_check: "2026年12月2日更新的Android 12功能与API概览明确应用声明HIDE_OVERLAY_WINDOWS权限并调用setHideOverlayWindows(true)后，系统在其窗口可见期间强制隐藏所有持有SYSTEM_ALERT_WINDOW应用绘制的TYPE_APPLICATION_OVERLAY覆盖层，直击银行木马覆盖钓鱼。"
---

# [事件] Android 12 setHideOverlayWindows()与HIDE_OVERLAY_WINDOWS防叠加层规范（2026-12更新）：一键屏蔽所有TYPE_APPLICATION_OVERLAY悬浮窗

## 0. §四.4 界面诱骗一句话自检
> 2026年12月2日更新的Android 12功能与API概览明确应用声明HIDE_OVERLAY_WINDOWS权限并调用setHideOverlayWindows(true)后，系统在其窗口可见期间强制隐藏所有持有SYSTEM_ALERT_WINDOW应用绘制的TYPE_APPLICATION_OVERLAY覆盖层，直击银行木马覆盖钓鱼。

## 1. 事件摘要与核心载体
Android Developers官方《功能和 API 概览（Android 12）》（2026年12月2日更新）系统介绍了Android 12针对悬浮窗覆盖钓鱼（Overlay Attack）的硬核反制接口：应用在清单声明HIDE_OVERLAY_WINDOWS并在登录、密码与转账窗口调用setHideOverlayWindows(true)后，无论恶意应用是否已成功诱骗用户授予SYSTEM_ALERT_WINDOW权限，系统均在敏感窗口可见期间强制隐藏所有第三方TYPE_APPLICATION_OVERLAY窗口。该防线迫使现代银行木马放弃单纯悬浮窗覆盖，转而诱获无障碍服务利用全屏Activity瞬时抢占或黑屏遮罩配合ATS自动操作。

## 2. 端侧交互行为链（4 阶段）
1. 银行木马已成功诱导受害者授予SYSTEM_ALERT_WINDOW权限，企图在受害者打开网银登录页时叠加高仿输入悬浮窗窃密 → 2. 接入Android 12 setHideOverlayWindows(true)的网银窗口进入前台后，系统瞬间隐藏所有第三方TYPE_APPLICATION_OVERLAY覆盖窗 → 3. 攻击者常规悬浮窗失效，被迫升级诱导无障碍服务（Accessibility）直接拉起独立全屏钓鱼Activity顶替原网银界面，或采用无障碍节点直读 → 4. 端侧防线需在保护金融App的同时，对无障碍服务监控金融包名瞬间拉起第三方全屏Activity的顶替钓鱼实施强拦截

## 3. 权威披露核心信号与界面诱骗机制
> Android 12通过HIDE_OVERLAY_WINDOWS与setHideOverlayWindows(true)在敏感窗口可见期强制隐藏所有第三方TYPE_APPLICATION_OVERLAY覆盖层。

## 4. 3B Agent 端侧防御与检测要点
金融与高敏App应在认证与交易界面强制启用setHideOverlayWindows(true)；端侧HSDR需联动拦截恶意应用在悬浮窗受阻后转而借无障碍拉起全屏钓鱼Activity的替代攻击。

## 5. 权威一手信源
- [功能和 API 概览 (Android 12) - Android Developers](https://developer.android.com/about/versions/12/features?hl=zh-cn)
