---
title: "Eclectic Light macOS Sequoia 屏幕录制、辅助功能与完全磁盘访问 TCC 授权及 Entitlements 边界"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M1"]
date: "2025-03-03"
source_vendor: "The Eclectic Light Company"
source_url: "https://eclecticlight.co/2025/03/03/managing-privacy-protected-devices/"
hop: "Hop 241A-241B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M1", "Hop241"]
---

# Eclectic Light macOS Sequoia 屏幕录制、辅助功能与完全磁盘访问 TCC 授权及 Entitlements 边界

> **平台**：macOS ｜ **高危权限诱导子类**：`M1` ｜ **披露日期**：2025-03-03 ｜ **一手来源**：[Managing privacy-protected devices - The Eclectic Light Company](https://eclecticlight.co/2025/03/03/managing-privacy-protected-devices/)（The Eclectic Light Company）

## 1. §0 诱骗环节与行为序列

研究梳理了 macOS Sequoia“隐私与安全性”下核心 TCC 受保护能力的技术前置条件：摄像头与麦克风等需应用同时具备签名固化 Entitlements 与 Info.plist 中的用途说明（UsageDescription），而屏幕与系统音频录制（ScreenCapture）、辅助功能（Accessibility）与完全磁盘访问（SystemPolicyAllFiles）允许由用户在设置面板中手动勾选添加。攻击者正是针对这三项可由用户手动勾选的最高危 TCC 开关，通过假安装向导与伪造权限说明诱导用户亲自完成授权。

- **典型诱饵与交互链**：伪装会议/清理/工具应用 -> 规避严格签名 Entitlement 限制，重点诱导用户在系统设置中手动勾选屏幕录制、辅助功能或完全磁盘访问。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 静态比对应用 Info.plist 中的 UsageDescription 文案、签名 Entitlements 与其实际调用的屏幕捕获/辅助功能 API 是否存在伪装背离。 |
| **HSDR（运行时行为检测与阻断）** | 监控通过 CGRequestScreenCaptureAccess 或系统设置跳转频繁诱导开启 ScreenCapture、Accessibility、SystemPolicyAllFiles 的未公证应用。 |
| **page-tagger（界面/语义识别）** | 识别应用内引导用户点击“+”号或拨动屏幕录制/辅助功能/完全磁盘访问开关的图文诱导遮罩。 |
| **3B Agent（端侧智能体研判与提示）** | 在用户即将手动勾选屏幕录制、辅助功能或完全磁盘访问前，结合应用签名可信度与业务属性给出高风险阻断建议。 |

## 3. 一手参考来源

- [Managing privacy-protected devices - The Eclectic Light Company](https://eclecticlight.co/2025/03/03/managing-privacy-protected-devices/) — The Eclectic Light Company（2025-03-03）
