---
title: "[事件] Android官方PendingIntent安全规范剖析可变待处理Intent（fillIn）劫持未导出组件与缺失FLAG_ONE_SHOT重放越权风险"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球"
date: "2023-12"
hop: "Hop-127A"
ui_self_check: "当合法应用通过通知或跨应用交互发出未标记FLAG_IMMUTABLE的可变PendingIntent时，持有通知监听等权限的恶意应用可调用fillIn()篡改未填充字段，借合法应用身份访问未导出私有组件或无限重放敏感操作。"
---

# [事件] Android官方PendingIntent安全规范剖析可变待处理Intent（fillIn）劫持未导出组件与缺失FLAG_ONE_SHOT重放越权风险

## 0. §四.4 界面诱骗一句话自检
> 当合法应用通过通知或跨应用交互发出未标记FLAG_IMMUTABLE的可变PendingIntent时，持有通知监听等权限的恶意应用可调用fillIn()篡改未填充字段，借合法应用身份访问未导出私有组件或无限重放敏感操作。

## 1. 事件摘要与核心载体
Android Developers官方安全风险指南《待处理Intent（PendingIntent）》深度揭示系统维护令牌PendingIntent的两大经典提权与滥用风险：其一为“可变PendingIntent”，若发送方未设置PendingIntent.FLAG_IMMUTABLE且内部Intent未完全限定目标组件与包名，接收或截获该令牌的恶意应用（例如持有NotificationListenerService权限监听通知的应用）可利用fillIn()逻辑补填目标字段，借原发应用身份与权限访问原本未导出的内部私有组件；其二为缺失FLAG_ONE_SHOT导致的重放攻击，允许恶意应用反复触发本应仅执行一次的敏感授权或交易动作。

## 2. 端侧交互行为链（4 阶段）
1. 合法应用经通知栏、小部件或跨应用接口发出未标记FLAG_IMMUTABLE或FLAG_ONE_SHOT的PendingIntent令牌 → 2. 恶意应用（如获通知监听权限的监听器）截获该PendingIntent引用 → 3. 调用fillIn()篡改内部未限定目标组件/参数字段，或反复重放未加一次性标志的令牌 → 4. 借原发合法应用的高权限上下文绕过导出限制访问私有组件或重复触发敏感操作

## 3. 权威披露核心信号与界面诱骗机制
> 未标记FLAG_IMMUTABLE的可变PendingIntent可被恶意应用通过fillIn()篡改指向未导出组件，缺失FLAG_ONE_SHOT则面临敏感操作无限重放风险。

## 4. 3B Agent 端侧防御与检测要点
端侧HSDR需监控第三方通知监听服务或非预期进程截获并篡改/重放其他应用PendingIntent触发跨包启动私有组件的异常行为。

## 5. 权威一手信源
- [PendingIntent Security Risks - Android Developers](https://developer.android.com/privacy-and-security/risks/pending-intent?hl=zh-cn)
