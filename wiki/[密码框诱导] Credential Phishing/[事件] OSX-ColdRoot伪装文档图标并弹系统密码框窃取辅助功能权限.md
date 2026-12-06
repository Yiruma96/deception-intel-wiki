---
title: "[事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限"
category: "[密码框诱导] Credential Phishing"
prefix: "[事件]"
hop: "Hop-59B"
region: "全球"
date: "2018-02"
created: "2026-12-06"
tags:
  - "密码框诱导"
  - "Hop-59B"
  - "端侧界面诱骗"
---

# [事件] OSX-ColdRoot伪装文档图标并弹系统密码框窃取辅助功能权限

## 0. §四.4 界面诱骗一句话自检

> 受害者双击伪装为文本文档图标的恶意macOS应用后，在立即弹出的原生风格系统认证密码框中被诱导输入管理员口令，导致辅助功能TCC权限被篡改并开启键盘记录。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-59B` ｜ **活跃地区**：全球 ｜ **时间**：`2018-02`
- **核心摘要**：OSX/ColdRoot将木马伪装为文本文档图标的macOS应用（com.apple.audio.driver2.app），诱导双击后立即弹出原生系统认证密码框骗取管理员口令，随即篡改辅助功能TCC权限并持久化开启键盘记录与远控。

## 2. 端侧用户诱导行为链（四步法）

1. 将恶意.app伪装成文本文档图标隐藏扩展名诱导双击 → 2. 立即弹出标准macOS认证对话框索要管理员密码 → 3. 受害者输入密码后程序静默无界面反馈 → 4. 提权写入辅助功能权限与自启项实现键盘监听与远控

## 3. 一手通报与诱骗话术原话

> com.apple.audio.driver2 wants to make changes. Type your password to allow this.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

在Finder中开启显示所有文件扩展名，遇到双击看似文档却弹出系统密码框的异常行为应立即取消并查杀。

## 5. 一手核验信源

1. [Tearing Apart the Undetected (OSX)Coldroot RAT - Objective-See](https://objective-see.org/blog/blog_0x2A.html)
2. [OSX/Coldroot and the RAT invasion - Intego](https://www.intego.com/mac-security-blog/osxcoldroot-and-the-rat-invasion/)

---

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] macOS_Dockster_KeyloggerLaunchAgent_8da09fec|[sample] macOS_Dockster_KeyloggerLaunchAgent_8da09fec（OSX.Dockster Universal Fat键盘记录间谍软件：Carbon击键拦截+LaunchAgents隐蔽驻留）]]（`sha256:8da09fec9262` · 本地实样已落盘）
- [[samples/[sample] macOS_BlackHole_FakePasswordTextField_d1a0c589|[sample] macOS_BlackHole_FakePasswordTextField_d1a0c589（OSX.BlackHole/Musminim 4.8MB远控：伪造Password输入窗与屏幕/按键监控）]]（`sha256:d1a0c589b3ac` · 本地实样已落盘）
- [[samples/[sample] macOS_Leverage_KeyChainOsascript_df4321cd|[sample] macOS_Leverage_KeyChainOsascript_df4321cd（OSX.Leverage/FlashyComposer 2.2MB间谍样本：KeyChainItem访问+osascript+LaunchAgents驻留）]]（`sha256:df4321cdbb22` · 本地实样已落盘）
- [[samples/[sample] macOS_SniperSpy_CredPromptKeylog_529a6592|[sample] macOS_SniperSpy_CredPromptKeylog_529a6592（SniperSpy商业间谍软件：自定义账户密码窗+AuthorizationExecuteWithPrivileges提权监控）]]（`sha256:529a659259e1` · 本地实样已落盘）

- [`[sample] ColdRoot_com.apple.audio.driver_M5-01_f8cf1ae8.md`](./samples/%5Bsample%5D%20ColdRoot_com.apple.audio.driver_M5-01_f8cf1ae8.md) — 实测未签名 Mach-O（盗用 `com.apple.audio.driver` 系统包名 + `LSUIElement=true` 空名无图标隐身 + 弹密码框提权篡改 `TCC.db`）
- [`[sample] ElectrumStealer_IOHID_M2C-01_1c2aa370.md`](./samples/%5Bsample%5D%20ElectrumStealer_IOHID_M2C-01_1c2aa370.md) — 携带真实 Apple `Developer ID` 签名实测样本（假 Electrum 钱包窃助记词 + 调用 `IOHIDManagerCreate` 过权全局键盘监听）
- [`[sample] macOS_CGEventTap_Keylogger_M2C-02_1420302b.md`](./samples/%5Bsample%5D%20macOS_CGEventTap_Keylogger_M2C-02_1420302b.md) — 8.4 MB Objective-C Mach-O 实测样本（直接导入 `@_CGEventTapCreate` 全局击键钩子 + `system.privilege.admin` 管理员提权探测 + `LaunchAgents` 持久化）
