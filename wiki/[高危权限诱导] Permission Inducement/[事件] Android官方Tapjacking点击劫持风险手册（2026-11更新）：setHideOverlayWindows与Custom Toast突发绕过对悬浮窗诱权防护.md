# [事件] Android官方Tapjacking点击劫持风险手册（2026-11更新）：setHideOverlayWindows与Custom Toast突发绕过对悬浮窗诱权防护

- **追踪批次**：`Hop-158A`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：Android官方安全风险手册Tapjacking（2026-11-16更新）系统梳理了SYSTEM_ALERT_WINDOW悬浮窗遮挡、Custom Toast后台滥用（Toast burst绕过）与Activity sandwich三类点击劫持攻击，以及Window.setHideOverlayWindows()防护机制，直接刻画了A5悬浮窗叠加诱导点击高危权限确认按钮的核心手法。

## 1. 机制与诱骗面综述

依据Android Developers官方《Tapjacking》安全指南（2026-11-16更新，对应OWASP `MASVS-PLATFORM`）：Tapjacking是Android端的点击劫持攻击，恶意应用通过`SYSTEM_ALERT_WINDOW`半透明/伪装悬浮窗、自定义`Toast.setView()`（即便Android 11+封禁后台自定义Toast，攻击者仍可通过短时连续触发的Toast burst在特定场景下规避视觉限制）或Activity sandwich（三明治任务栈穿插）覆盖在系统权限审批页、无障碍确认窗或金融转账按钮上方，将敏感按钮伪装为“领红包”“继续游戏”“下一步”等无害控件。为此Android提供`Window.setHideOverlayWindows(true)`与`filterTouchesWhenObscured`等防护机制，防止非系统浮层遮挡安全关键界面。

## 2. 端侧四阶段交互链

1. 恶意App先以“悬浮提词/游戏准星/清理加速球”名义骗取`SYSTEM_ALERT_WINDOW`悬浮窗权限，或在低版本/特定路径下构造连续Custom Toast遮挡层 → 2. 恶意程序在后台静默拉起系统“授予无障碍权限”“激活设备管理器”或“安装未知应用”确认Activity → 3. 与此同时，恶意浮层精准对齐底层系统“允许/激活”按钮坐标，在表层渲染“点击领取现金奖励”或“完成网络测速”的虚假大按钮，并设置透传触摸属性 → 4. 受害者连续点击虚假按钮时，触摸事件实际穿透命中底层高危权限授权开关，在毫不知情下完成提权

## 3. 核心要点提炼

> A5点击劫持结合`SYSTEM_ALERT_WINDOW`、Toast burst与Activity sandwich将高危系统审批按钮伪装为无害互动控件，是无声绕过用户知情同意的典型UI诱骗机制。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应在系统设置、权限审批与金融核心窗口强制校验`setHideOverlayWindows`与触摸遮挡标志（`FLAG_WINDOW_IS_OBSCURED`），对重叠覆盖在系统确认按钮坐标上的第三方可透传浮层或高频Toast突发直接拦截并杀进程；SG与3B Agent需对同时申请悬浮窗与无障碍/安装权限的新装App实施强关联风控。

## 5. 一手验证来源

- [Tapjacking | Security - Android Developers](https://developer.android.com/privacy-and-security/risks/tapjacking)
