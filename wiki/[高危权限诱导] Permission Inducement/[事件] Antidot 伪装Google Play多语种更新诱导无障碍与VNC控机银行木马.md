---
title: "[事件] Antidot 伪装Google Play多语种更新诱导无障碍与VNC控机银行木马"
category: "高危权限诱导"
hop: "Hop 26B"
active_period: "2024-05 – 2025"
region: "全球多语言地区（衍生 AppLite 企业变种）"
target_os: "Android"
schema_version: v2.1
status: verified
sources_count: 2
tags:
  - 事件档案
  - 高危权限诱导
  - "Hop 26B"
---

# [事件] Antidot 伪装Google Play多语种更新诱导无障碍与VNC控机银行木马

> **归属类别**：`[高危权限诱导] Permission Inducement` ｜ **活跃周期**：2024-05 – 2025 ｜ **主要波及地区**：全球多语言地区（衍生 AppLite 企业变种） ｜ **目标端侧**：Android ｜ **关联组织/家族**：Antidot / AppLite 运营团伙

## 一、事件核心摘要

Cyble 与 Zimperium 披露的 Android 银行木马 Antidot 以多语言伪造 Google Play 更新页面（企业变种 `AppLite` 伪装为 `EmployeesCRM`）诱导侧载，通过 WebSocket 实时维持 35 项远控指令，结合无障碍权限、WebView 覆盖与 MediaProjection VNC 实施窃密控屏。

## 二、4 阶段端侧诱骗与交互行为链

- 1. 多语言假 Play 更新页诱骗：根据设备语言渲染高仿 `Google Play Update` 提示页诱导侧载恶意 APK。
- 2. 诱导开启无障碍服务：启动后借系统更新名义强制诱导授予 Accessibility 权限并自动点击授权。
- 3. WebSocket 实时双向控管：以 `ping`/`pong` 心跳维持 WebSocket 长连接，支持 35 项指令及 `SOS` 自毁卸载。
- 4. 覆盖窃密与 VNC 远控：弹出 WebView 钓鱼覆盖层，同步启用 MediaProjection 远程控屏、键盘记录与呼叫转移。

## 三、关键指标、损失数据与伪装特征（IoCs / Markers）

- 初始样本 SHA-256：`a6f6e6fb44626f8e609b3ccb6cbf73318baf01d08ef84720706b205f2864b116`；企业变种：`AppLite`（`EmployeesCRM`）。

## 四、一手权威报告逐字原话

> A new Android Banking Trojan, “Antidot,” masquerading as a Google Play update application, displays fake Google Play update pages in multiple languages, indicating a wide range of targets.

## 五、端侧安全检测智能体防御锚点（SG / HSDR / page-tagger / 3B Agent）

- page-tagger: 识别浏览器中仿冒 Google Play 更新并直接触发 APK 下载的落地页；HSDR: 拦截非商店更新包的无障碍+WebSocket+VNC 组合。

## 六、一手权威信源

- [New Antidot Android Banking Trojan Masquerading as Fake Google Play Updates - Cyble](https://cyble.com/blog/new-antidot-android-banking-trojan-masquerading-as-google-play-updates/)
- [AppLite: A New AntiDot Variant Targeting Mobile Employee Devices - Zimperium](https://zimperium.com/blog/applite-a-new-antidot-variant-targeting-mobile-employee-devices)
