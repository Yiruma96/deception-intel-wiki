---
title: "[事件] Android官方粘性广播（Sticky Broadcasts）风险规范披露仅凭自动授予权限即可跨包窃听、篡改与阻断系统与应用状态广播"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2024-09"
hop: "Hop-131A"
ui_self_check: "Android粘性广播（Sticky Broadcast）无法限定接收方权限且忽略包名过滤，低权限恶意应用仅凭安装期自动授予的BROADCAST_STICKY即可读取、伪造或借高优先级接收器篡改并丢弃有序广播。"
---

# [事件] Android官方粘性广播（Sticky Broadcasts）风险规范披露仅凭自动授予权限即可跨包窃听、篡改与阻断系统与应用状态广播

## 0. §四.4 界面诱骗一句话自检
> Android粘性广播（Sticky Broadcast）无法限定接收方权限且忽略包名过滤，低权限恶意应用仅凭安装期自动授予的BROADCAST_STICKY即可读取、伪造或借高优先级接收器篡改并丢弃有序广播。

## 1. 事件摘要与核心载体
Android Developers官方安全风险文档《Sticky Broadcasts》系统拆解粘性广播的跨应用越权缺陷：由于系统粘性缓存重放广播时不应用Intent包名过滤器，也不携带发送方权限上下文，任何应用无需用户审批仅凭安装时自动授予的android.permission.BROADCAST_STICKY权限，即可向任意接收器伪造发送广播、窃取缓存在粘性队列中的敏感信息，或通过注册高优先级BroadcastReceiver拦截有序粘性广播并篡改结果数据乃至直接丢弃广播，造成跨应用状态欺骗与未授权行为触发。

## 2. 端侧交互行为链（4 阶段）
1. 零敏感权限恶意应用仅声明安装期自动批准的BROADCAST_STICKY权限诱导用户安装 → 2. 监听并读取其他应用或组件遗留在系统粘性缓存中的广播数据（绕过setPackage限制） → 3. 注册高优先级接收器截获目标应用的有序粘性广播，篡改返回状态或直接丢弃正常事件 → 4. 伪造虚假状态广播诱发目标应用执行非预期敏感动作或触发界面异常引导

## 3. 权威披露核心信号与界面诱骗机制
> Android官方规范明确粘性广播缓存重放会忽略包名过滤且仅需自动授予的BROADCAST_STICKY权限，易被低权恶意应用窃听、伪造或高优先级截断。

## 4. 3B Agent 端侧防御与检测要点
端侧SG应标记仍在使用sendStickyBroadcast传递认证或状态令牌的应用组件，建议全面迁移至本地LiveData或带显式签名权限校验的定向组件通信。

## 5. 权威一手信源
- [Sticky Broadcasts | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/sticky-broadcast)
