---
title: "[sample] MacStealer_AppleAppOsascript_c802c94d（785KB Universal Fat伪造AppleApp临时签名调用osascript假密码框链）"
category: 密码框诱导
platform: macOS
family: MacStealer-AppleApp
sha256: c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a
archive_sha256: 65f19df7270ca159e45e3a23ac713a07f716e7d1ad27b3778efc90243289765d
first_seen: 2025-2026
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["generic_appleapp_system_name_impersonation"]
evasion_techniques: ["universal_fat_adhoc_appleapp_id", "compile_time_string_encryption"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-AppleApp]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacStealer_AppleAppOsascript_c802c94d（785KB Universal Fat伪造AppleApp临时签名调用osascript假密码框链）

> **一句话核心结论**：785 KB Universal Fat macOS 窃密载荷，Ad-Hoc 标识伪装为 `AppleApp-5555...`（零苹果证书），加密大部分字符串仅残留 `osascript` 调用入口用于在运行期唤起系统假密码弹窗。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a` |
| 威胁家族 / 平台 / 日期 | **MacStealer-AppleApp** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 原始文件名 / 体积 | `c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.macho` / `785,424` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=AppleApp-55554944e1c39825c0b73c5eb392cc62f56da7c9`) |
| 静态行为命中 | `osascript` |
| 本地样本实体路径 | [c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\c802c94d0836039aa986e66200233bdf84a9f68512e7ba6d22e93ab679309d4a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极简静态暴露 + 运行期 osascript**：双架构原生二进制冒用 `AppleApp` 命名却无苹果公证链，静态仅命中 `osascript`，再次印证动态监测非系统进程拉起 `osascript` 密码框的核心价值。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`generic_appleapp_system_name_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_adhoc_appleapp_id`, `compile_time_string_encryption`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
