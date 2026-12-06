---
title: "[事件] Zimperium移动威胁观察剖析Manic自动化权限收割指令get_more_rights与disable_gp：无障碍接管后连环自启通知监听、全文件与关Play Protect案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "东欧与全球"
date: "2026-09"
hop: "Hop-113A"
ui_self_check: "攻击者只需诱骗受害者打开唯一一道无障碍服务门禁，木马随即下发get_more_rights与disable_gp自动化指令，由无障碍脚本全自动点击放行通知监听、全盘文件访问、悬浮窗、省电豁免并关闭Google Play Protect。"
---

# [事件] Zimperium移动威胁观察剖析Manic自动化权限收割指令get_more_rights与disable_gp：无障碍接管后连环自启通知监听、全文件与关Play Protect案

## 0. §四.4 界面诱骗一句话自检
> 攻击者只需诱骗受害者打开唯一一道无障碍服务门禁，木马随即下发get_more_rights与disable_gp自动化指令，由无障碍脚本全自动点击放行通知监听、全盘文件访问、悬浮窗、省电豁免并关闭Google Play Protect。

## 1. 事件摘要与核心载体
结合 Zimperium Mobile Threat Watch 与 ThreatFabric 对 `Manic` 银行-间谍融合木马远程指令集的细粒度拆解，揭示了现代安卓高危权限诱导从“多轮人工弹窗说服”向“**单点突破无障碍 + 一键全自动自授权收割**”的工业化演进。攻击者在攻破第一道防线（诱骗开启 `AccessibilityService`）后，无需再费力用多套社工话术分别讨要后续权限，只需由 C2 下发 **`get_more_rights`** 指令，木马即自动依次驱动系统运行时权限、**通知监听（Notification Listener）**、所有文件访问（All-Files）、悬浮窗（Overlay）与电池优化豁免界面并模拟点击全部放行；同时配合 **`disable_gp`** 指令通过 UI 自动化关闭 `Google Play Protect`、配合 **`geo`** 自动开启设备定位，以及经无障碍直接锁定屏幕，在数秒内完成对整机所有高敏权限的静默统括。

## 2. 端侧交互行为链（4 阶段）
1. **L0 集中精力攻破单一无障碍权限入口**：首屏界面仅聚焦于诱导受害者开启 `AccessibilityService`，大幅降低用户面对十余个权限弹窗时的警惕与流失率。
2. **L1 触发get_more_rights全自动连环自授权**：C2 下发 `get_more_rights` 指令，无障碍引擎自动跳转并点击同意通知监听、所有文件访问、悬浮窗叠加与省电豁免。
3. **L2 触发disable_gp与geo自动拆盾并开定位**：通过 UI 自动化进入 Google Play 设置关闭 `Play Protect` 实时扫描，并自动打开系统定位开关。
4. **L4 全权限监控与远程锁屏金融盗刷**：集齐所有高敏权限后无感截留 OTP、窃取文件与实时坐标，并在盗刷瞬间经无障碍锁屏掩护操作。

## 3. 权威披露原话与界面诱骗信号
> 指令级剖析表明，Manic 的 get_more_rights 与 disable_gp 自动化序列证明：一旦无障碍这第一张多米诺骨牌倒下，通知监听、全文件访问、悬浮窗乃至 Play Protect 开关都会在数秒内被 UI 自动化悉数攻陷。

## 4. 3B Agent 端侧防御与检测要点
- **SG（静态图谱）**：检测无障碍服务代码中集成串联跳转 `ACTION_NOTIFICATION_LISTENER_SETTINGS`、`ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION`、`ACTION_MANAGE_OVERLAY_PERMISSION` 及 Play Protect 设置页的批量自授权状态机。
- **HSDR（高敏行为识别）**：在系统设置关键安全页面（通知使用权、Play Protect、所有文件管理、悬浮窗）严格禁止来自第三方无障碍服务的 `ACTION_CLICK` 模拟点击事件。
- **3B Agent**：将“无障碍服务首次开启后 `30` 秒内高频自动跳转多个系统权限设置页”定为最高危自授权劫持特征，瞬时切断无障碍绑定并回滚变更。

## 5. 权威一手信源
- [Manic Malware Blends Mobile Banking Fraud & Spyware Capabilities via Accessibility Automation - Zimperium Mobile Threat Watch](https://zimperium.com/blog/mobile-threat-watch/manic-malware-blends-mobile-banking-fraud-and-spyware-capabilities)
