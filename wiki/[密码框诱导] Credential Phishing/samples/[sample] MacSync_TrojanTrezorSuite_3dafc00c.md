---
title: "[sample] MacSync_TrojanTrezorSuite_3dafc00c（铁证配对二阶段木马化io.trezor.TrezorSuite硬件钱包二进制直连jmpbowl.space）"
category: 密码框诱导
platform: macOS
family: MacSync-TrezorTrojan
sha256: 3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c
archive_sha256: 838cfbe38060c0f7936fc265f8de6f3071839747f3004a22a1c2128699ade680
first_seen: 2025-2026
parent_event: "[[[事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip"
attack_surface: ["macos_hardware_wallet_app_replacement", "macos_native_fake_pwd_dialog"]
coercion_mechanisms: ["trojanized_trezor_suite_seed_phrase_trap", "native_appkit_dialog_impersonation"]
evasion_techniques: ["spoofed_io_trezor_trezorsuite_adhoc_id", "universal_fat_139kb_swap_binary"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacSync-TrezorTrojan]
created: 2026-12-07
updated: 2026-12-07
---

# [sample] MacSync_TrojanTrezorSuite_3dafc00c（铁证配对二阶段木马化io.trezor.TrezorSuite硬件钱包二进制直连jmpbowl.space）

> **一句话核心结论**：与第 15 轮 AppleScript（`81b40952`）构成端到端配对铁证的二阶段木马化硬件钱包二进制（139 KB Universal Fat）：Ad-Hoc 伪造官方标识 `io.trezor.TrezorSuite`，直连同源 C2 `jmpbowl[.]space/trezor/start/a754c907...` 借原生界面套取冷钱包 24 词助记词。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c` |
| 威胁家族 / 平台 / 日期 | **MacSync-TrezorTrojan** / macOS / `2025-2026` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 假冒Trezor硬件钱包数据泄露通知诱导克隆Trezor Suite输入助记词盗币案]] |
| 原始文件名 / 体积 | `3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.macho` / `139,120` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=io.trezor.TrezorSuite`) |
| 静态行为命中 | `native_ui_dialog` |
| 本地样本实体路径 | [3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\3dafc00c3c65b1abe74a9933c3ff94455fee4e982e16f4378748997664facb6c.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨样本端到端供应链调包配对铁证**：第 15 轮样本 `81b40952` 包含下载端点 `jmpbowl[.]space/trezor/...`，而本实样 Mach-O 二进制直接内嵌同一基础设施启动回传点 `hxxps://jmpbowl[.]space/trezor/start/a754c9073f856dcf...`，完整还原“一阶段 AppleScript 调包本机钱包 → 二阶段假 Trezor Suite 启动盗助记词”闭环。
- **签名身份强冲突**：CodeDirectory 填报 `io.trezor.TrezorSuite` 却仅为 Ad-Hoc 临时签名（无 SatoshiLabs 官方 Developer ID 证书），同时命中 `native_ui_dialog`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_hardware_wallet_app_replacement`, `macos_native_fake_pwd_dialog`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`trojanized_trezor_suite_seed_phrase_trap`, `native_appkit_dialog_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_io_trezor_trezorsuite_adhoc_id`, `universal_fat_139kb_swap_binary`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
