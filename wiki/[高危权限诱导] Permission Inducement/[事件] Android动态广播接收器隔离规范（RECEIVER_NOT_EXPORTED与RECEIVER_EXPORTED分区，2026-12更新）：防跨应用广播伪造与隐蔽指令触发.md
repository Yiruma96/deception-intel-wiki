# [事件] Android动态广播接收器隔离规范（RECEIVER_NOT_EXPORTED与RECEIVER_EXPORTED分区，2026-12更新）：防跨应用广播伪造与隐蔽指令触发

- **追踪批次**：`Hop-153A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：2026年12月2日更新的Android广播安全规范强制动态注册广播接收器显式区分RECEIVER_NOT_EXPORTED与RECEIVER_EXPORTED并分区注册，封堵同机侧载木马伪造内部广播触发目标应用敏感动作或窃听敏感广播数据。

## 1. 机制与诱骗面综述

Android Developers官方《Broadcasts overview》（2026年12月2日更新）明确要求动态注册的BroadcastReceiver必须显式标注RECEIVER_NOT_EXPORTED（仅接收系统广播与本应用内部广播，拒绝外部及其他应用伪造）或RECEIVER_EXPORTED，并建议将混合监听多类广播的接收器严格拆分。在端安全对抗中，未隔离的动态广播接收器常被同机侧载恶意软件用于发起跨应用广播欺骗（触发敏感转账状态刷新、弹出欺诈引导页或窃听携带敏感令牌的隐式广播），强化广播导出分区有效收窄了同机横向利用面。

## 2. 端侧四阶段交互链

1. 受害者手机同时存在高敏业务App与一款权限极少的侧载灰产/恶意App → 2. 若高敏App未按Android 14+规范以RECEIVER_NOT_EXPORTED隔离内部动态广播接收器，恶意App即可发送伪造自定义广播触发内部状态变更或窃听未加权广播内容 → 3. 全面强制RECEIVER_NOT_EXPORTED分区后，外部应用无法向受保护内部接收器投递伪造广播 → 4. 端侧SG应在静态审计中检查非系统工具App滥用RECEIVER_EXPORTED暴露敏感控制接口或向他包高频群发自定义探测广播的行为

## 3. 核心要点提炼

> Android 2026年12月广播规范强制动态接收器显式分区标注RECEIVER_NOT_EXPORTED，阻断同机侧载恶意软件借伪造跨应用广播横向触发敏感操作。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

应用侧对所有内部动态广播接收器一律显式声明RECEIVER_NOT_EXPORTED；端侧HSDR需监控未知侧载应用向他包高频发送非标准自定义Broadcast的横向探测行为。

## 5. 一手验证来源

- [Broadcasts overview | Background work - Android Developers](https://developer.android.com/develop/background-work/background-tasks/broadcasts)
