---
title: "[事件] GhostClicker伪装闪光来电提醒应用借功能开关诱开无障碍与伪造GMS组件广告点击案"
category: "[高危权限诱导] Permission Inducement"
date: "2026-12-06"
tags: ["高危权限诱导", "无障碍服务", "GhostClicker", "功能按需触发", "按钮语义反转", "GMS冒名", "广告点击欺诈", "在野样本"]
family: "GhostClicker"
platform: "Android"
---

# [事件] GhostClicker 伪装闪光来电提醒应用借功能开关诱开无障碍与伪造 GMS 组件广告点击案

## 1. 事件与威胁概要
GhostClicker 是 2017 年由 Trend Micro 公开披露并在野长期活跃的 Android 广告点击欺诈与设备接管木马家族，常以“来电/短信/通知闪光提醒（Flash Alerts on Call and SMS）”等高频工具类应用形态分发，通过向用户提供真实可用的手电筒/来电闪光外壳降低戒心，随后在用户主动拨动“通知闪光（Notification）”开关时触发原生弹窗诱导开启无障碍服务（`NotificationService`），并同步在后台以 `com.google.android.gms.logs.*` 命名空间与 `Plus Service` 标签冒充 Google Play Services 注册空策略设备管理器实现保活与卸载对抗。

## 2. 典型诱导机制与对抗边界（端侧检测关键启示）
1. **“良性外观+按需触发”构成的边界挑战**：与冷启动 0 步强阻断的银行木马不同，GhostClicker 仅在用户主动切换 `FLASH ON NOTIFICATION` 开关时才弹出原生说明弹窗，且服务静态配置中 `canRetrieveWindowContent=False`、`canPerformGestures=False`，拒权后亦不进入死循环重拉——若端侧仅依赖“冷启动强阻断”或“强能力位”单一规则，极易漏检。
2. **语义反转与空白元数据对抗**：在部分变体（如 `cde36fe7b8`）中，应用名故意前置空格（`" Flash Alerts on Call and SMS"`），无障碍服务同时省略 `android:label` 与 `android:description`（系统列表显示“未提供描述”），且 `strings.xml` 中故意将 `yes_title="Not now"` 与 `no_title="Now"` 语义反转，诱导用户在误判按钮含义的情况下进入系统无障碍设置。
3. **伪造系统命名空间共现**：静态图谱（SG）与包体元数据可捕获其非 Google 签名却内嵌 `com.google.android.gms.logs` 组件与 `Plus Service` 设备管理器的高置信伪造信号，从而与真实无障碍辅助工具精准区分。

## 3. 公开参考来源
- Trend Micro Research (2017): *GhostClicker Adware is a Phantom-Like Android Click Fraud* (`hxxps://www[.]trendmicro[.]com/en_us/research/17/h/ghostclicker-adware-is-a-phantomlike-android-click-fraud[.]html`)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Android_GhostClicker_AssistiveTouch_ZeroA11y_FakeGMSAdmin_4dd7e249|[sample] Android_GhostClicker_AssistiveTouch_ZeroA11y_FakeGMSAdmin_4dd7e249（GhostClicker免无障碍实样Assistive Touch：冷启动悬浮窗无限逼权循环+双设备管理器寄生伪包com.google.android.gms.logs）]]（`sha256:4dd7e249e520` · 本地实样已落盘）
- [[samples/[sample] Android_GhostClicker_RamCleaner_AmitCodenameBaitSwitch_814e7b92|[sample] Android_GhostClicker_RamCleaner_AmitCodenameBaitSwitch_814e7b92（GhostClicker实样Ram Cleaner：不可取消弹窗用无关人名代号amit掩护无障碍+按钮暗度陈仓跳用量访问页）]]（`sha256:814e7b92fcd2` · 本地实样已落盘）
- [GhostClicker (`com.fashlightalerts.vnm` / `b5d008ab`) — 闪光工具按需开关诱开无障碍与伪造GMS组件实测逆向](samples/[sample]%20GhostClicker_com.fashlightalerts.vnm_b5d008ab.md)
- [GhostClicker (`com.flashalertsoncalltt.vnm` / `cde36fe7`) — 按钮语义反转(Not now去开启)与前置空格伪装实测逆向](samples/[sample]%20GhostClicker_com.flashalertsoncalltt.vnm_cde36fe7.md)
