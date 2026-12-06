---
title: "[sample] BackTrack 原生 NSAlert 逐字诱导前往 Universal Access 面板开启文本击键记录实测逆向（a4992455）"
type: sample-analysis
category: 高危权限诱导
family: BackTrack
platform: macOS
sha256: a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718
package: BackTrack/BackTrack
app_name: "BackTrack"
date_analyzed: 2026-12-06
parent_event: "../[事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限.md"
attack_surface: macOS_TCC_AccessibilityLure
coercion_mechanisms: [native_nsalert_redirect, soft_initial_a11y_lure]
evasion_techniques: [unsigned_minimal_macho, native_appkit_no_script]
solvable_layers: [SG, HSDR, page-tagger, 3B-Agent]
tags: [sample-analysis, BackTrack, macOS, 高危权限诱导, 密码框诱导, NSAlert诱导, UniversalAccess面板, 击键日志记录]
---

# 实测样本逆向剖析：BackTrack（`a4992455`）

> **核心归档结论**：本样本（`BackTrack.zip`，仅 31 KB 压缩包、101 KB 未签名极简 Mach-O）展示了桌面端 **最轻量化的原生 `NSAlert` 辅助功能诱导范式**。它无需庞大跨平台框架或复杂混淆脚本，启动后直接通过原生 AppKit `NSAlert` 弹出明确指引，诱导用户前往系统偏好设置的辅助功能面板勾选放行：**`"Universal Access System Preferences panel before BackTrack can log text, or uncheck"`**，一旦在系统设置中获批辅助控制（对应鸿蒙 PC `ohos.permission.CONTROL_DEVICE`），即可跨全桌面持续捕获用户键入的文本与口令内容。

---

## 一、样本元数据与原生指引证据

| 字段 | 实测值 |
| --- | --- |
| **SHA-256** | `a499245509baddea463e0967cc35fb826f0d08116aca3fb288a341d536b07718` |
| **家族 / 来源** | BackTrack（Objective-See macOS Malware Collection 实测档案 `M4-02`） |
| **核心可执行体** | `BackTrack/BackTrack`（101,248 字节，**`signature_status = unsigned`**） |
| **UI 载体与原版逐字文案** | 原生 **`NSAlert`**；逐字引导文案：**`"Universal Access System Preferences panel before BackTrack can log text, or uncheck"`** |

---

## 二、攻击手法与对端侧检测的启示

1. **极简原生二进制规避脚本审计**：仅 101 KB 的纯原生 Mach-O 即可通过 `NSAlert` 发起高危辅助控制（Accessibility / Universal Access）诱导，不触发任何 `osascript`、Shell 或 WebView 检测规则。
2. **SG + page-tagger 联合拦截**：一档纯 UTG 即可从 `NSAlert` 原生文本树完整读取「引导前往系统偏好设置辅助功能面板以记录文本（`log text`）」的高敏意图，结合 `unsigned` 未签名状态与目标 `CONTROL_DEVICE` 权限，在跳转设置页前即刻完成低成本拦截。
