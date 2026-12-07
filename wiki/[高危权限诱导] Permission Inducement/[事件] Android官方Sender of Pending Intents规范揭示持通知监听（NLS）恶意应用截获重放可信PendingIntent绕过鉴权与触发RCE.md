---
title: "[事件] Android官方Sender of Pending Intents规范揭示持通知监听（NLS）恶意应用截获重放可信PendingIntent绕过鉴权与触发RCE"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-139A"
ui_self_check: "若应用仅凭PendingIntent.getCreator*()或getTarget*()判定发送方身份，持有NotificationListenerService的恶意应用即可截获可信应用的PendingIntent并重放冒充发送方绕过认证，甚至借同名侧载包规避包名校验。"
---

# [事件] Android官方Sender of Pending Intents规范揭示持通知监听（NLS）恶意应用截获重放可信PendingIntent绕过鉴权与触发RCE

## 0. §四.4 界面诱骗一句话自检
> 若应用仅凭PendingIntent.getCreator*()或getTarget*()判定发送方身份，持有NotificationListenerService的恶意应用即可截获可信应用的PendingIntent并重放冒充发送方绕过认证，甚至借同名侧载包规避包名校验。

## 1. 事件摘要与核心载体
Android Developers官方安全风险规范《Sender of Pending Intents》（归属OWASP MASVS-CODE）明确警示开发者切勿将PendingIntent的创建者（Creator）等同于发送者（Sender）：调用PendingIntent.getCreator*()或getTarget*()仅返回原始创建方，而持有NotificationListenerService（通知监听服务）等能力的恶意应用可截获其他可信应用发出的PendingIntent并主动重放发送；若接收端据此做出认证或授权决策，将直接引发鉴权绕过乃至基于不可信输入的远程代码执行；官方同时强调侧载应用可与Play商店包名重叠，必须结合Binder.getCallingUid()、API 34+ BroadcastReceiver.getSentFromUid()及调用方签名严格鉴权。

## 2. 端侧交互行为链（4 阶段）
1. 恶意应用以“通知管理/消息提醒”名义诱导Android用户授予NotificationListenerService通知监听权限 → 2. 后台持续截获高信任目标应用发出的通知中携带的PendingIntent对象 → 3. 主动向依赖PendingIntent.getCreator*()做身份校验的接收组件重放该PendingIntent → 4. 借创建者可信身份绕过认证授权逻辑，执行越权操作或注入不可信数据

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范警示持有NotificationListenerService的恶意应用可截获并重放他应用PendingIntent，依赖getCreator*()鉴权将导致认证绕过。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应静态检出以PendingIntent.getCreatorPackage()作为权限审批依据的高危逻辑，强制改用Binder.getCallingUid()并校验调用方证书签名。

## 5. 权威一手信源
- [Sender of Pending Intents | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/sender-of-pending-intents)
