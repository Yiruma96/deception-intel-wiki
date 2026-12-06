---
title: "[sample] MacStealer_MacIRCLoader_4b973335（430KB x86_64 Ad-Hoc macircloader原生界面与浏览器钱包窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacIRCLoader
sha256: 4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4
archive_sha256: e41ddb35dcbd48dd6dbe30f6ac4e467b94e4736f8e59002341c5eef9820ab507
first_seen: 2025-2026
parent_event: "[[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip"
attack_surface: ["macos_native_stealer_binary", "macos_browser_credential_theft", "macos_native_fake_pwd_dialog"]
coercion_mechanisms: ["native_appkit_dialog_impersonation"]
evasion_techniques: ["adhoc_macircloader_codesign", "native_binary_string_reduction"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacIRCLoader]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_MacIRCLoader_4b973335（430KB x86_64 Ad-Hoc macircloader原生界面与浏览器钱包窃密载荷）

> **一句话核心结论**：430 KB x86_64 macOS 窃密加载器（Ad-Hoc CodeDirectory 直留构建名 `macircloader-5555...`），同时命中 `browser_or_wallet_theft` 与 `native_ui_dialog`，结合原生弹窗窃取浏览器与加密钱包凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4` |
| 威胁家族 / 平台 / 日期 | **MacIRCLoader** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] MacStealer借DMG载体弹出假System Preferences密码框窃取钥匙串回传Telegram]] |
| 原始文件名 / 体积 | `4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.macho` / `430,816` 字节 |
| 载荷形态 / 签名链 | `Mach-O x86_64` / `Ad-Hoc 临时签名` (`id=macircloader-55554944313b46d8f71234a491450f0e159019f9`) |
| 静态行为命中 | `browser_or_wallet_theft, native_ui_dialog` |
| 本地样本实体路径 | [4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\4b973335755bd8d48f34081b6d1bea9ed18ac1f68879d4b0a9211bbab8fa5ff4.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **未隐藏构建名与原生弹窗面**：Ad-Hoc 临时签名暴露 `macircloader-55554944313b...` 工程标识，内含浏览器/钱包凭据收割与原生 UI 对话框调用特征。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_native_fake_pwd_dialog`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`native_appkit_dialog_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`adhoc_macircloader_codesign`, `native_binary_string_reduction`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
