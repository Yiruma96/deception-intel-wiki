---
title: "[事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari"
schema_version: "2.3"
entry_type: "事件"
hop: "Hop-57-Daily"
category: "[密码框诱导] Credential Phishing"
is_apt: false
region: "全球macOS用户"
date: "2026-08"
ui_self_check: "受害者先经ClickFix网页诱导运行命令，随后面对桌面弹出带仿冒“系统设置”Dock图标的原生密码框（提示“Installer wants to make changes. Enter your password to allow this.”）误信为真系统授权而输入开机密码。"
tags:
  - "Hop-57-Daily"
  - "RealWorldCase"
  - "UI诱骗合标"
---

# [事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari

## 0. §四.4 界面诱骗一句话自检
> 受害者先经ClickFix网页诱导运行命令，随后面对桌面弹出带仿冒“系统设置”Dock图标的原生密码框（提示“Installer wants to make changes. Enter your password to allow this.”）误信为真系统授权而输入开机密码。

## 1. 事件摘要与核心载体
Jamf Threat Labs 2026 年 8 月深度披露新型 macOS 窃密器 AmnesiaStealer：摆脱传统黑产易被查杀的 AppleScript `osascript` 对话框，改用原生界面框架绘制高仿系统密码框并在程序坞（Dock）同步显示酷似“系统设置”的图标，本地实时校验密码正确性后，利用 `tmutil` 创建 APFS 本地快照绕过隐私保护窃取 Safari Cookie 与浏览器凭据。

## 2. 端侧交互行为链（4 阶段）
1. 通过 ClickFix 网页诱骗 macOS 用户在 Terminal 粘贴执行初始下载命令 → 2. 载荷拉起原生非 AppleScript 密码弹窗并附带仿冒 System Settings 的 Dock 图标 → 3. 提示“Installer wants to make changes”诱骗用户输入开机密码并执行本地密码正确性验证 → 4. 利用骗得的 `sudo` 密码挂载 APFS TimeMachine 快照绕过 TCC 限制窃取 Safari Cookie。

## 3. 权威披露原话与界面诱骗信号
> It is not the AppleScript display dialog typical of commodity macOS stealers, and the title and body come from the encrypted configuration: "Installer" and "Installer wants to make changes. Enter your password to allow this." Also a legitimate looking Dock icon is showing up that mimics System Settings.

## 4. 3B Agent 端侧防御与检测要点
端侧不可仅依赖监控 `osascript` 检测假密码框，需在窗口服务层校验任何渲染“Installer wants to make changes”与系统设置图标的进程是否具备苹果官方平台签名，并拦截非备份工具调用 `tmutil localsnapshot` + `mount_apfs`。

### 实测在野样本逆向剖析（直接挂载）

| 家族 / 实测包名 | SHA-256 | 深度逆向提取的诱骗话术、权限与代码特征 | 单包详情 |
| :--- | :--- | :--- | :--- |
| `AmnesiaStealer` / `macos-hybrid-stealer` | `5cabc30fd1bd2f90...` | Rust 原生 `NSAlert.rs` 跳过 `osascript` + 读取官方 `SystemSettings.icns` + `dscl -authonly` / `sudo -S` + `/tmp/.snap_tcc` APFS 快照绕过 TCC 窃 Safari Cookies | [查看完整逆向](./samples/%5Bsample%5D%20AmnesiaStealer_macos-hybrid-stealer_5cabc30f.md) |

## 5. 权威一手信源
- [Jamf Threat Labs: AmnesiaStealer macOS Infostealer & Native Password Prompt](https://www.jamf.com/blog/amnesia-stealer-macos-infostealer-clickfix/)
- [[[sample] MacStealer_MacOSAgentUI_4e2c0396]] — 330 KB Universal Fat macOS 窃密载荷（Ad-Hoc 标识 `macos-agent-5555...`），跳过 `osascript` 改用原生 `AppKit`/`SwiftUI` 界面接口（`native_ui_dialog`）绘制假系统认证窗以绕过纯脚本监控。
