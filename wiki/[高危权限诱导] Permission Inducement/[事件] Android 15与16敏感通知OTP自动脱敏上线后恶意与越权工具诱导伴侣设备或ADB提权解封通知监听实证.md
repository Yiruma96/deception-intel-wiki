---
title: "[事件] Android 15与16敏感通知OTP自动脱敏上线后恶意与越权工具诱导伴侣设备或ADB提权解封通知监听实证"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2026-10"
hop: "Hop-93A"
ui_self_check: "用户在Android 15或16手机上按跨端同步或辅助工具引导开启普通通知使用权后发现验证码仍被系统隐藏，随即被二次引导绑定伴侣设备或通过无线调试执行appops授予敏感通知读取权。"
---

# [事件] Android 15与16敏感通知OTP自动脱敏上线后恶意与越权工具诱导伴侣设备或ADB提权解封通知监听实证

## 0. §四.4 界面诱骗一句话自检
> 用户在Android 15或16手机上按跨端同步或辅助工具引导开启普通通知使用权后发现验证码仍被系统隐藏，随即被二次引导绑定伴侣设备或通过无线调试执行appops授予敏感通知读取权。

## 1. 事件摘要与核心载体
自Android 15起（并在Android 16进一步扩展），系统引入“敏感通知保护（Sensitive Notifications）”机制，对未受信任的第三方NotificationListenerService自动脱敏抹除含一次性密码（OTP/2FA）的通知正文；针对该防线，部分越权工具与新型侧载载荷在新手引导页设计两段式提权话术，诱导用户额外完成CompanionDeviceManager伴侣设备关联或开启无线调试执行appops授予RECEIVE_SENSITIVE_NOTIFICATIONS特权以恢复全量验证码截取。

## 2. 端侧交互行为链（4 阶段）
1. 第三方应用引导用户在系统设置开启常规NotificationListenerService通知使用权 → 2. Android 15/16系统层自动识别双因素OTP通知并对非信任监听器隐藏验证码内容 → 3. 应用前端检测OTP被脱敏后弹出进阶配置向导诱导绑定伴侣设备或开启无线ADB提权 → 4. 通过特权接口赋予RECEIVE_SENSITIVE_NOTIFICATIONS标志重新获取明文银行与社交2FA动态码

## 3. 权威披露原话与界面诱骗信号
> 安全研究与工程架构披露指出，Android 15及16默认对非受信任通知监听器遮蔽2FA一次性密码通知，越权应用唯有在引导流程中进一步诱导用户通过伴侣设备配对或ADB Shell调用appops开启RECEIVE_SENSITIVE_NOTIFICATIONS权限方可绕过脱敏限制。

## 4. 3B Agent 端侧防御与检测要点
结合SG + HSDR严密监控非穿戴硬件管理应用调用CompanionDeviceManager请求关联，并拦截任何通过本机无线ADB对侧载包执行appops set RECEIVE_SENSITIVE_NOTIFICATIONS allow的绕过链。

## 5. 权威一手信源
- [MASWE-0037: Android 15 and 16 OTP Redaction for Sensitive Notifications](https://gulertech.co.uk/mobile/maswe-0037-sensitive-data-exposed-via-notifications/)
- [Android 15+ Sensitive Notifications Redaction and RECEIVE_SENSITIVE_NOTIFICATIONS Architecture](https://github.com/thtbee/nectarlink/blob/main/docs/PLAN.md)
