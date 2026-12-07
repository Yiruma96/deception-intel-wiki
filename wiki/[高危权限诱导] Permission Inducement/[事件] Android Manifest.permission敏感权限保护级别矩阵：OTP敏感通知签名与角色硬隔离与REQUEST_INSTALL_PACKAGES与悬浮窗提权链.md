---
title: "[事件] Android Manifest.permission敏感权限保护级别矩阵：OTP敏感通知签名与角色硬隔离与REQUEST_INSTALL_PACKAGES与悬浮窗提权链"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-12"
hop: "Hop-144A"
ui_self_check: "Android官方Manifest.permission规范明确区分敏感OTP通知读取（signature|preinstalled|knownSigner|role保护级别）与普通通知监听、未知应用安装（REQUEST_INSTALL_PACKAGES）及悬浮窗（SYSTEM_ALERT_WINDOW）的授权边界，厘清多阶段投毒木马的权限阶梯。"
---

# [事件] Android Manifest.permission敏感权限保护级别矩阵：OTP敏感通知签名与角色硬隔离与REQUEST_INSTALL_PACKAGES与悬浮窗提权链

## 0. §四.4 界面诱骗一句话自检
> Android官方Manifest.permission规范明确区分敏感OTP通知读取（signature|preinstalled|knownSigner|role保护级别）与普通通知监听、未知应用安装（REQUEST_INSTALL_PACKAGES）及悬浮窗（SYSTEM_ALERT_WINDOW）的授权边界，厘清多阶段投毒木马的权限阶梯。

## 1. 事件摘要与核心载体
Android Developers官方《Manifest.permission API Reference》清晰划定了高危诱骗权限的系统保护级别矩阵：其中读取含OTP等敏感信息的通知与短信广播权限被收紧至signature|preinstalled|knownSigner|role高级别保护，非系统/非受信任角色应用即便诱获BIND_NOTIFICATION_LISTENER_SERVICE也无法明文截获受保护OTP；而REQUEST_INSTALL_PACKAGES（诱导开启“安装未知应用”实现Dropper二阶段释毒）与SYSTEM_ALERT_WINDOW（经ACTION_MANAGE_OVERLAY_PERMISSION与Settings.canDrawOverlays()检验）仍面向第三方应用开放用户手动审批，构成黑产构建“Dropper装毒→悬浮窗覆盖→无障碍提权”三联链的核心入口。

## 2. 端侧交互行为链（4 阶段）
1. Dropper木马首先借REQUEST_INSTALL_PACKAGES诱导受害者在系统设置开启“允许安装未知应用”，静默拉起二阶段Payload安装 → 2. 二阶段银行木马先尝试申请BIND_NOTIFICATION_LISTENER_SERVICE与RECEIVE_SMS，但在高版本Android遭遇OTP敏感通知签名/角色保护拦截 → 3. 攻击者转而经ACTION_MANAGE_OVERLAY_PERMISSION诱骗授予SYSTEM_ALERT_WINDOW悬浮窗权限，配合无障碍服务直接从界面读取验证码与支付凭据 → 4. 端侧SG应将单应用同时声明REQUEST_INSTALL_PACKAGES + SYSTEM_ALERT_WINDOW + BIND_NOTIFICATION_LISTENER_SERVICE列为典型银行木马权限指纹

## 3. 权威披露核心信号与界面诱骗机制
> Android将敏感OTP通知读取提升至signature/preinstalled/knownSigner/role保护级别，使木马愈发依赖未知来源安装与悬浮窗权限阶梯绕过。

## 4. 3B Agent 端侧防御与检测要点
端侧SG需对非应用商店类APK声明REQUEST_INSTALL_PACKAGES叠加SYSTEM_ALERT_WINDOW或通知监听权限触发强风险评级，并在安装阶段拦截链式二阶段APK释毒。

## 5. 权威一手信源
- [Manifest.permission | API reference - Android Developers](https://developer.android.com/reference/android/Manifest.permission)
