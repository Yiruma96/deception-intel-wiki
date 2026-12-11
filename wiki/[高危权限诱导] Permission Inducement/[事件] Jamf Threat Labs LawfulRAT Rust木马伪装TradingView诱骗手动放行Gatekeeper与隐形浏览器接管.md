---
title: "Jamf Threat Labs LawfulRAT Rust 木马伪装 TradingView 诱骗手动放行 Gatekeeper 与隐形浏览器接管"
category: "[高危权限诱导] Permission Inducement"
track: "高危权限诱导"
platform: "macOS"
subtypes: ["M2", "M3", "M4"]
date: "2026-12-08"
source_vendor: "Jamf Threat Labs"
source_url: "https://www.jamf.com/blog/lawfulrat-macos-rat/"
hop: "Hop 241A-241B"
schema_version: "v2.3"
tags: ["高危权限诱导", "macOS", "M2", "M3", "M4", "Hop241"]
---

# Jamf Threat Labs LawfulRAT Rust 木马伪装 TradingView 诱骗手动放行 Gatekeeper 与隐形浏览器接管

> **平台**：macOS ｜ **高危权限诱导子类**：`M2 / M3 / M4` ｜ **披露日期**：2026-12-08 ｜ **一手来源**：[LawfulRAT: Rust-Based macOS RAT Poses as TradingView - Jamf](https://www.jamf.com/blog/lawfulrat-macos-rat/)（Jamf Threat Labs）

## 1. §0 诱骗环节与行为序列

Jamf Threat Labs 披露了全新 Rust 编写的通用架构 macOS 远控窃密木马 LawfulRAT（内部自称“lawful support session”）：攻击者将 3.2 MB 恶意 DMG 伪装为 TradingView 安装器（内含 SystemInstall.app，使用伪造 com.apple.* 前缀与自签名），因无 Apple Developer ID 与公证会被 Gatekeeper 拦截，遂通过下载页话术诱导用户前往“系统设置 -> 隐私与安全性”点击“仍要打开”。运行后样本自复制至 ~/Library/Application Support/com.apple.updateservice/core，建立 LaunchAgent、~/.zshrc 与全局 Git hooks 三重持久化（附每 5 分钟自修复脚本），不仅窃取浏览器/钥匙串/加密钱包/开发者云凭据，更能在隐形虚拟桌面中操控受害者已登录的 Chromium 浏览器会话以直接绕过 MFA。

- **典型诱饵与交互链**：伪装 TradingView 安装器 DMG（SystemInstall.app） -> 诱导用户在系统设置点击“仍要打开”绕过 Gatekeeper -> 隐形虚拟屏操控已登录浏览器绕过 MFA。

## 2. 四层端侧防御与检测矩阵（SCHEMA v2.3）

| 防御层 | 检测/处置要点 |
| --- | --- |
| **SG（静态/安装前拦截）** | 拦截无公证自签名但伪装 com.apple.* 标识符与 TradingView 图标的 DMG/Mach-O 样本，以及内置 xorshift64* 混淆字符串的 Rust 二进制。 |
| **HSDR（运行时行为检测与阻断）** | 通过 Endpoint Security 监控进程写入 ~/Library/Application Support/com.apple.* 仿冒路径并同步修改 LaunchAgent、~/.zshrc 与全局 Git hooks 的三重持久化链。 |
| **page-tagger（界面/语义识别）** | 识别下载页及安装说明中诱导前往“系统设置 -> 隐私与安全性 -> 仍要打开”覆盖 Gatekeeper 拦截的社工引导步骤。 |
| **3B Agent（端侧智能体研判与提示）** | 当未公证应用被手动放行后立即尝试创建虚拟显示、克隆浏览器配置目录或写入 shell/Git 持久化钩子时，触发高危阻断告警。 |

## 3. 一手参考来源

- [LawfulRAT: Rust-Based macOS RAT Poses as TradingView - Jamf](https://www.jamf.com/blog/lawfulrat-macos-rat/) — Jamf Threat Labs（2026-12-08）
