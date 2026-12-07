# [事件] Android官方PendingIntent可变意图劫持与重放风险手册（2026-11更新）：FLAG_IMMUTABLE强制不可变阻断恶意fillIn提权调用

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：Android官方安全风险手册Pending intents（2026-11-06更新）剖析了可变PendingIntent被第三方恶意应用通过fillIn()篡改未填充字段进而以宿主高权限身份访问未导出组件，以及PendingIntent重放攻击的机理，揭示恶意通知监听木马（A4）截获高权应用通知内嵌PendingIntent实现隐蔽提权的侧道链路。

## 1. 机制与诱骗面综述

依据Android Developers官方《Pending intents》安全指南（2026-11-06更新，对应OWASP `MASVS-PLATFORM`）：`PendingIntent`允许应用A将预定义操作的系统令牌移交给应用B，使应用B得以借用应用A的UID与权限上下文执行目标动作。若宿主应用创建了未设`FLAG_IMMUTABLE`的可变`PendingIntent`且未明确指定`action`、`component`与`package`，具备通知监听权限（`NotificationListenerService`，A4）或接收广播的恶意App便可在截获该`PendingIntent`后调用`fillIn()`填充恶意目标组件，直接以高权限宿主身份触发未导出的敏感Activity、Service或读取受保护的ContentProvider，甚至反复重放一次性敏感操作令牌。

## 2. 端侧四阶段交互链

1. 恶意App以“通知汇总/防撤回消息助手”为名诱导用户开启通知使用权（`BIND_NOTIFICATION_LISTENER_SERVICE`，A4） → 2. 恶意服务在后台持续监听系统及其他高权限应用（如系统设置、钱包、企业IM）发出的状态栏通知，并提取其中附带的`PendingIntent` → 3. 若目标通知携带了未加`FLAG_IMMUTABLE`的可变隐式`PendingIntent`，恶意App通过`fillIn()`改写目标组件或附加URI授权标志并触发执行 → 4. 恶意代码借高权限宿主身份静默拉起未导出内部功能或越权读取受保护数据，全程无需额外向用户弹出新权限审批框

## 3. 核心要点提炼

> A4通知监听权限叠加高权应用的可变`PendingIntent`可演化为“无新弹窗”的隐蔽提权与组件劫持通道，强制`FLAG_IMMUTABLE`与显式组件绑定是关键止血线。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应在静态审计中扫描应用是否创建隐式可变`PendingIntent`并提示修复；HSDR需监控持有`NotificationListenerService`权限的第三方应用在后台高频触发非自身通知`PendingIntent`或调用`fillIn()`篡改目标的异常提权行为并即时阻断；3B Agent应对“消息防撤回/通知管理”类App索要全局通知监听给出风险警示。

## 5. 一手验证来源

- [Pending intents | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/pending-intent)
