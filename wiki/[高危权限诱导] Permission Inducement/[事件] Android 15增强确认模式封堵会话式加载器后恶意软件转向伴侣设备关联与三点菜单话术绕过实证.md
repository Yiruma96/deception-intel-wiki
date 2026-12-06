---
title: "[事件] Android 15增强确认模式封堵会话式加载器后恶意软件转向伴侣设备关联与三点菜单话术绕过实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-05"
hop: "Hop-87B"
ui_self_check: "在Android 15硬编码受信任安装源封锁无障碍与通知OTP读取后，新型涉诈与窃密应用转向诱导用户完成伴侣设备管理器配对弹窗或按分步浮窗手动解锁受限设置。"
---

# [事件] Android 15增强确认模式封堵会话式加载器后恶意软件转向伴侣设备关联与三点菜单话术绕过实证

## 0. §四.4 界面诱骗一句话自检
> 在Android 15硬编码受信任安装源封锁无障碍与通知OTP读取后，新型涉诈与窃密应用转向诱导用户完成伴侣设备管理器配对弹窗或按分步浮窗手动解锁受限设置。

## 1. 事件摘要与核心载体
随着Android 15引入增强确认模式（Enhanced Confirmation Mode，通过系统内置受信任商店XML白名单取代单纯Session安装判断）并对非受信NotificationListenerService自动脱敏隐藏短信OTP验证码，过去依赖SecuriDropper会话式API绕过受限设置的手法失效；攻击者随之转向诱导用户在系统弹窗批准CompanionDeviceManager可穿戴伴侣设备绑定（豁免OTP脱敏）或配合客服话术进应用详情手动解封。

## 2. 端侧交互行为链（4 阶段）
1. 侧载木马落地Android 15终端时被增强确认模式默认灰化封锁无障碍与通知监听开关 → 2. 界面展示伪装智能手表或安全令牌同步向导拉起CompanionDeviceManager配对确认框 → 3. 或展示动态长图指引用户打开应用信息页右上角菜单手动验证锁屏PIN解除受限设置 → 4. 利用伴侣设备豁免通道读取未脱敏OTP通知或激活无障碍服务实施自动化盗刷

## 3. 权威披露原话与界面诱骗信号
> In Android 15, Google uses Enhanced Confirmation Mode referring to an XML file of trusted installers to block sideloaded apps from Accessibility and redacts OTPs from NotificationListenerService, though apps connected through Companion Device Manager remain exempt.

## 4. 3B Agent 端侧防御与检测要点
在Android 15+端侧结合SG + HSDR重点审计非硬件厂商侧载应用异常拉起CompanionDeviceManager设备关联弹窗及分步诱导手动解除ECM受限设置的话术页面。

## 5. 权威一手信源
- [New security and privacy features in Android 15: Enhanced Confirmation Mode and OTP Redaction](https://www.kaspersky.com/blog/android-15-new-security-and-privacy-features/51311/)
- [Android 15 Behavior Changes: Enhanced Confirmation Mode and OTP Redaction](https://developer.android.com/about/versions/15/behavior-changes-all)
