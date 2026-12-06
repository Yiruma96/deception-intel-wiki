---
title: "[sample] MacStealer_MacOSAgentUI_4e2c0396（330KB Universal Fat伪系统代理macos-agent原生弹窗窃密器）"
category: 密码框诱导
platform: macOS
family: MacStealer-Agent
sha256: 4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f
archive_sha256: fbbbb0d2af754a9abdeba3db42f255bfa1d20790d07461c3e91f694dd28f5871
first_seen: 2025-2026
parent_event: "[[[事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip"
attack_surface: ["macos_native_fake_pwd_dialog", "macos_native_stealer_binary"]
coercion_mechanisms: ["native_appkit_or_swiftui_password_prompt", "system_agent_name_masquerade"]
evasion_techniques: ["universal_fat_adhoc_macos_agent", "non_applescript_native_dialog"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-Agent]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_MacOSAgentUI_4e2c0396（330KB Universal Fat伪系统代理macos-agent原生弹窗窃密器）

> **一句话核心结论**：330 KB Universal Fat macOS 窃密载荷（Ad-Hoc 标识 `macos-agent-5555...`），跳过 `osascript` 改用原生 `AppKit`/`SwiftUI` 界面接口（`native_ui_dialog`）绘制假系统认证窗以绕过纯脚本监控。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f` |
| 威胁家族 / 平台 / 日期 | **MacStealer-Agent** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari]] |
| 原始文件名 / 体积 | `4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.macho` / `330,032` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=macos-agent-555549449eb8e9e655a0340a9c3ccc269e59dd6c`) |
| 静态行为命中 | `native_ui_dialog` |
| 本地样本实体路径 | [4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\4e2c0396e96e3e5d763fdcba313ace876ca45333c7683a087698768ff2ea277f.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **非 AppleScript 原生弹窗规避实证**：无 `osascript` 调用特征，依托原生界面框架渲染仿系统密码对话框，验证端侧必须在窗口合成/进程归属层而非仅脚本层拦截密码诱骗。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_fake_pwd_dialog`, `macos_native_stealer_binary`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`native_appkit_or_swiftui_password_prompt`, `system_agent_name_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_macos_agent`, `non_applescript_native_dialog`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
