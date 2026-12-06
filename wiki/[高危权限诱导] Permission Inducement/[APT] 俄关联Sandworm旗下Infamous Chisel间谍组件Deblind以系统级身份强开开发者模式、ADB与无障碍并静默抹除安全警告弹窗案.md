---
title: "[APT] 俄关联Sandworm旗下Infamous Chisel间谍组件Deblind以系统级身份强开开发者模式、ADB与无障碍并静默抹除安全警告弹窗案"
schema_version: "2.3"
entry_type: "APT"
category: "[高危权限诱导] Permission Inducement"
region: "乌克兰与东欧"
date: "2023-09"
hop: "Hop-109A"
ui_self_check: "受控军事或涉密安卓终端在无用户手动设置情况下被静默开启开发者选项、ADB调试与无障碍监控，且第三方安全应用原本应弹出的“ADB与开发模式已激活”风险提示框被定向屏蔽关闭。"
---

# [APT] 俄关联Sandworm旗下Infamous Chisel间谍组件Deblind以系统级身份强开开发者模式、ADB与无障碍并静默抹除安全警告弹窗案

## 0. §四.4 界面诱骗一句话自检
> 受控军事或涉密安卓终端在无用户手动设置情况下被静默开启开发者选项、ADB调试与无障碍监控，且第三方安全应用原本应弹出的“ADB与开发模式已激活”风险提示框被定向屏蔽关闭。

## 1. 事件摘要与核心载体
Lookout 威胁实验室深度逆向了俄罗斯军情关联 APT 组织 `Sandworm` 在 `Infamous Chisel` 行动中使用的专属安卓监控应用 `Deblind`（内部追踪代号 `InfamousChiselSurv`）。与常规用户态木马需逐项弹窗讨要权限不同，攻击者在实战物理接触或前置提权后将 `Deblind` 植入为系统级应用（System App），直接篡改底层系统配置项：若未开启则强制激活设备“开发者选项（Developer features）”、强制开启 `ADB` 调试桥、强制启用自身 `AccessibilityService` 将全机屏幕交互事件以 JSON 格式持续记录于本地存储，并专门定位第三方安全防护软件以**关闭关于“当前 ADB 与开发者模式处于激活状态”的界面安全警告弹窗**，使受害者在毫无界面异样感知的情况下长期暴露于全量输入监控与调试接管之下。

## 2. 端侧交互行为链（4 阶段）
1. **L0 定向战场/涉密终端系统级植入**：通过前置漏洞利用或物理截获通道将 `Deblind` 安装至安卓系统分区赋予系统级特权。
2. **L1 静默篡改三项核心高危系统开关**：自动检测并开启系统“开发者选项”、`ADB` 调试接口与自身无障碍服务（`AccessibilityService`），绕过用户态手动点击流程。
3. **L2 定向消音第三方安全界面告警**：主动修改设备上第三方安全软件的配置状态，屏蔽并禁用针对“ADB 与开发模式开启”的风险提醒弹窗，制造界面安全假象。
4. **L4 全量无障碍事件JSON落盘回传**：后台静默监听所有前台应用的界面节点与文本输入，序列化为本地 JSON 日志供 `Infamous Chisel` 工具链提取。

## 3. 权威披露原话与界面诱骗信号
> Lookout 逆向证实，Sandworm 的 Deblind 组件不仅在系统层自动拉起开发者模式、ADB 与无障碍全量事件记录，还专门编写了抑制第三方应用弹出 ADB/开发模式开启警告的逻辑，从视觉层面彻底消除受害者察觉异常的可能。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：在固件与系统分区基线校验中审计非 OEM 官方签名的新增 System App 及其对 `Settings.Global.ADB_ENABLED`、`ENABLED_ACCESSIBILITY_SERVICES` 的写操作代码。
- **HSDR（高敏行为识别）**：独立于第三方应用本地配置，由底层可信度量模块直接核验 `adb_enabled`、`development_settings_enabled` 与活动无障碍列表与用户显式交互记录的一致性。
- **3B Agent**：发现未经锁屏认证与设置界面触摸轨迹而突变的 ADB/无障碍开启状态时，立即触发硬件级不可屏蔽告警。

## 5. 权威一手信源
- [Deblind Analyzed: Dissecting Russian Sandworm APT's Infamous Chisel Android Spyware Enabling ADB, Accessibility & Suppressing Warnings - Lookout](https://www.lookout.com/threat-intelligence/article/russian-sandworm-apt-infamous-chisel-deblind-spyware)
