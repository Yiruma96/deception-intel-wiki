---
title: "[sample] AMOS_BrewImageTool_82a92b07（2026-12-06 冒充Homebrew组件brew.mxcl.image_tool+CoreGraphics 5.32MB加密窃密器）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99
first_seen: 2026-12-06
parent_event: "[[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82a92b07c2ee9285\82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["homebrew_developer_package_impersonation"]
evasion_techniques: ["spoofed_brew_mxcl_adhoc_id", "large_base64_encrypted_payload_sections", "universal_fat_5mb_padding"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] AMOS_BrewImageTool_82a92b07（2026-12-06 冒充Homebrew组件brew.mxcl.image_tool+CoreGraphics 5.32MB加密窃密器）

> **一句话核心结论**：2026-12-06 同期捕获的 5.32 MB AMOS 变种，特意将 Ad-Hoc 签名标识伪装为 macOS 开发者常用的 Homebrew 服务命名风格 `brew.mxcl.image_tool` 并链接 `CoreGraphics`，与 `78642c46` 共用同一套 Base64 加密打包模板。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99` |
| 威胁家族 / 平台 | **AMOS** / macOS |
| 捕获日期（MalwareBazaar） | `2026-12-06` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密]] |
| 原始样本名 / 体积 | `macho_82a92b07c2ee.bin` / `5,316,992` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=brew.mxcl.image_tool` |
| 本地样本实体路径 | [82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/82a92b07c2ee9285/82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\82a92b07c2ee9285\82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.macho`) |
| 本地加密归档包（密码 `infected`） | [82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Homebrew 命名伪装定向欺骗开发者**：标识符 `brew.mxcl.image_tool` 模仿 `brew services` 托管组件规范，结合 `CoreGraphics` 与 `CoreServices` 链接及大量 Base64 高熵密文块，专门针对通过假 Homebrew 搜索广告或 ClickFix 感染的 macOS 开发者终端。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 非 `/opt/homebrew` 路径落地的 Ad-Hoc `brew.mxcl.*` 5.3 MB 高熵密文二进制 | **直接命中** |
| `HSDR` | 捕获其运行期触发 `osascript`/原生假系统密码框及批量读取开发凭据与钥匙串 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`homebrew_developer_package_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_brew_mxcl_adhoc_id`, `large_base64_encrypted_payload_sections`, `universal_fat_5mb_padding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
