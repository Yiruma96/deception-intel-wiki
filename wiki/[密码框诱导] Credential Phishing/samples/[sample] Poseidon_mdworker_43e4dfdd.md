---
title: "[sample] Poseidon_mdworker_43e4dfdd（冒充Spotlight进程mdworker_shared的Universal Fat窃密载荷）"
category: 密码框诱导
platform: macOS
family: Poseidon
sha256: 43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b
first_seen: 2026-07-14
parent_event: "[[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\43e4dfdd3c1295e5\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["apple_system_daemon_name_impersonation"]
evasion_techniques: ["universal_fat_binary", "adhoc_uuid_codesign", "string_encryption_minimal_cleartext", "runtime_popen_system_applescript"]
solvable_layers: ["HSDR", "SG"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, Poseidon]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Poseidon_mdworker_43e4dfdd（冒充Spotlight进程mdworker_shared的Universal Fat窃密载荷）

> **一句话核心结论**：2026-07-14 捕获的 Poseidon 通用双架构（Universal Fat，431 KB）Mach-O 窃密载荷，文件名伪装成 Apple Spotlight 系统索引进程 `mdworker_shared`，Ad-Hoc 临时签名并高度加密字符串，仅暴露 `_popen`/`_system` 符号用于运行期唤起假密码弹窗与外传。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b` |
| 威胁家族 / 平台 | **Poseidon** / macOS |
| 捕获日期（MalwareBazaar） | `2026-07-14` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Poseidon Stealer借搜索广告伪造macOS软件DMG引导右键打开并弹假密码框案]] |
| 原始样本名 / 体积 | `mdworker_shared` / `431,696` 字节 |
| 本地样本实体路径 | [43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/43e4dfdd3c1295e5/43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\43e4dfdd3c1295e5\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho`) |
| 本地加密归档包（密码 `infected`） | [43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **系统守护进程名伪装**：样本原始落盘名为 `mdworker_shared`（与 macOS 官方 CoreServices Spotlight 工作进程同名），借此混淆活动监视器与轻量日志审计。
- **签名与双架构特征**：Mach-O Universal Fat 涵盖 x86_64 与 arm64 双架构，仅具备 Ad-Hoc 临时签名（`flags=0x2`，identifier `payload-55554944f302d4343fb43b1ea8707724b594bb3f`，非官方 Apple 签名）。
- **静态字符串加密与动态执行面**：二进制仅动态链接 `libSystem.B.dylib` 与 `libc++.1.dylib`，静态可见敏感明文几乎为零，仅残留 `_popen` 与 `_system` 外部符号，表明其将 AppleScript 密码弹窗文案、目标路径与 C2 URL 全部加密编译，运行期解密后经 Shell/管道触发。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 进程名冒充 `/System/Library/Frameworks/.../mdworker_shared` 却位于非系统路径且仅为 Ad-Hoc `payload-5555...` 签名 | **直接命中** |
| `HSDR` | 捕获非系统签名二进制经 `_popen`/`_system` 拉起 `osascript` 假密码框及读取钥匙串/浏览器库 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apple_system_daemon_name_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_uuid_codesign`, `string_encryption_minimal_cleartext`, `runtime_popen_system_applescript`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`
