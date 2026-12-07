# [事件] MITRE ATT&CK Android广播接收器事件触发持久化规范（T1624.001，2026-05更新）：监听解锁、短信与跨应用广播及Android 8+动态注册对抗边界

- **追踪批次**：`Hop-164A`
- **涉及地区**：全球
- **披露/更新时间**：2026-05
- **§0 准入自检**：MITRE ATT&CK 2026-05-12更新移动子技术规范T1624.001（Event Triggered Execution: Broadcast Receivers）阐明恶意App在Android 8+限制清单静态隐式广播后，转向借前台/无障碍服务动态注册BroadcastReceiver精准监听屏幕解锁、网络切换、收到短信及跨应用事件，以在最高转化时机精准弹出诱骗界面。

## 1. 机制与诱骗面综述

依据MITRE ATT&CK《Event Triggered Execution: Broadcast Receivers (T1624.001)》（2026年5月12日更新）：Android系统及各类应用通过全局广播Intent通报开机完成、屏幕解锁、网络状态变更与新短信到达等关键事件。尽管Android 8（API 26）封堵了清单静态注册大部分隐式广播的路径，但恶意应用在骗取无障碍服务或常驻前台服务保活后，可于运行时动态注册上下文相关`BroadcastReceiver`，不仅能监听开机/解锁重启恶意载荷，还能监听其他敏感应用发出的跨应用广播，精准捕捉受害者刚解锁手机或收到银行短信的黄金毫秒窗口，立即弹出钓鱼覆盖层或触发自动化窃密脚本。

## 2. 端侧四阶段交互链

1. 恶意App借助无障碍服务或常驻通知前台服务维持进程存活，并在运行时动态注册多个系统与跨应用`BroadcastReceiver` → 2. 接收器静默守候`USER_PRESENT`（屏幕解锁）、`SMS_RECEIVED`（短信到达）或特定金融/安全应用广播信号 → 3. 一旦捕捉到目标触发事件，恶意程序在毫秒级内唤醒并精准弹出伪造登录悬浮窗、假安全校验窗或启动静默指令 → 4. 借事件驱动唤醒既降低平时后台电量与行为暴露，又大幅提升钓鱼弹窗的时机迷惑性

## 3. 核心要点提炼

> 动态注册广播接收器使恶意载荷得以精准锚定“屏幕刚解锁”“短信刚到达”等高脆弱瞬间触发UI诱骗，是A1/A4/A5联动的核心触发器。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR需关联监控第三方应用在捕获`USER_PRESENT`/`SMS_RECEIVED`等系统广播后2秒内突然拉起全屏覆盖窗或跳转高危权限设置页的异常因果链；SG应在静态与动态沙箱中标记监听大量跨应用敏感广播的非系统APK。

## 5. 一手验证来源

- [Event Triggered Execution: Broadcast Receivers, Sub-technique T1624.001 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1624/001/)
