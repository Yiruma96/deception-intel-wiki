---
title: "Ostorlab 安卓 FLAG_SECURE 防截屏边界局限与第三方覆盖层无障碍绕过防御矩阵"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "Android"
subtypes: ["A5", "A6"]
date: "2025-12-29"
source_vendor: "Ostorlab"
source_url: "https://blog.ostorlab.co/understanding-android-flag-secure-screen-security.html"
hop: "Hop 239A-239B"
schema_version: "v2.3"
tags: ["高危权限诱导", "Android", "A5", "A6", "Hop239"]
---

# Ostorlab 安卓 FLAG_SECURE 防截屏边界局限与第三方覆盖层无障碍绕过防御矩阵

> **平台**：Android ｜ **高危权限诱导子类**：`A5 / A6` ｜ **披露日期**：2025-12-29 ｜ **一手来源**：[FLAG_SECURE on Android: Block Screenshots and Recording - Ostorlab Blog](https://blog.ostorlab.co/understanding-android-flag-secure-screen-security.html)（Ostorlab）

## 1. §0 诱骗环节与行为序列

研究剖析了金融与密码管理应用广泛依赖的 FLAG_SECURE 标志在对抗现代权限诱导木马时的结构性盲区：FLAG_SECURE 仅能阻止像素级截屏与录屏，无法阻止恶意应用在敏感窗口之上绘制 SYSTEM_ALERT_WINDOW 钓鱼覆盖层，也无法阻止已获授权的无障碍服务直接读取视图树文本与输入事件；攻击者借此在受保护的银行页面上叠加假输入框或直接读取明文密码与验证码。研究进一步明确了 Android 12+ 的 Window.setHideOverlayWindows(true) 与 Android 14+ 的 View.setAccessibilityDataSensitive() / setContentSensitivity() 协同防御边界。

- **典型诱饵与交互链**：金融应用仅开启 FLAG_SECURE -> 恶意应用诱导开启覆盖层或无障碍 -> 绕过截屏限制直接叠加假登录框或抓取视图树敏感文本。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 在应用合规扫描中核验金融及敏感页面是否同步启用 setHideOverlayWindows 与 setAccessibilityDataSensitive，而非仅依赖 FLAG_SECURE。 |
| **HSDR（运行时行为检测与阻断）** | 当高敏感业务窗口处于前台时，动态阻断非系统级覆盖层绘制并限制非正规辅助工具类无障碍服务读取其视图节点。 |
| **page-tagger（界面/语义识别）** | 对含密码、卡号、OTP 字段的敏感视图自动打标，辅助端侧策略引擎对覆盖窗口和无障碍事件实施分级脱敏。 |
| **3B Agent（端侧智能体研判与提示）** | 向用户和开发者解释高风险权限叠加场景，在检测到无障碍服务读取金融敏感控件时触发实时拦截提示。 |

## 3. 一手参考来源

- [FLAG_SECURE on Android: Block Screenshots and Recording - Ostorlab Blog](https://blog.ostorlab.co/understanding-android-flag-secure-screen-security.html) — Ostorlab（2025-12-29）
