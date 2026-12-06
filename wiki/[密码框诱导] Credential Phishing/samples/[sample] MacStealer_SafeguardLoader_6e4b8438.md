---
title: "[sample] MacStealer_SafeguardLoader_6e4b8438（12.2MB Universal Fat冒充Telegram验证机器人Safeguard.loader窃取Web3钱包）"
category: 密码框诱导
platform: macOS
family: Safeguard-MacStealer
sha256: 6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0
archive_sha256: 5f149735edfdeb58ec969f6850c7f934fbb9073ab44d479e1df1aa067d71fd91
first_seen: 2025-2026
parent_event: "[[[事件] Telegram小程序盲签Drainer及Discord邀请码与书签劫持]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip"
attack_surface: ["macos_native_stealer_binary", "macos_crypto_wallet_theft"]
coercion_mechanisms: ["fake_telegram_safeguard_bot_verification_lure"]
evasion_techniques: ["universal_fat_12mb_bloated_binary", "adhoc_safeguard_loader_id"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, Safeguard-MacStealer]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_SafeguardLoader_6e4b8438（12.2MB Universal Fat冒充Telegram验证机器人Safeguard.loader窃取Web3钱包）

> **一句话核心结论**：12.2 MB Universal Fat macOS 窃密器，Ad-Hoc 临时签名直接命名为 **`Safeguard.loader`**，精准呼应 2025–2026 年席卷 Web3 社群的“假 Telegram Safeguard 入群人机验证”跨端窃密链，专攻浏览器凭据与加密钱包。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0` |
| 威胁家族 / 平台 | **Safeguard-MacStealer** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Telegram小程序盲签Drainer及Discord邀请码与书签劫持]] |
| 归档内文件名 / 体积 | `6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.macho` / `12,265,952` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=Safeguard.loader`) |
| 静态行为特征命中 | `browser_or_wallet_theft` |
| 本地样本实体路径 | [6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\6e4b84389afb4683e19f921ce3f54703fb6bb146fbdbffac3e398894074c0fa0.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Telegram Safeguard 生态定向命名实证**：12,265,952 字节双架构 C++ 载荷将 CodeDirectory 设为 `Safeguard.loader`（Ad-Hoc 零证书），静态命中 `browser_or_wallet_theft`，与上游假 Telegram Safeguard 网页/小程序 ClickFix 诱导形成端到端样本呼应。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc 12 MB 膨胀二进制 + `Safeguard.loader` 钓鱼生态标识 + 钱包窃密特征 | **直接命中** |
| `HSDR` / `3B-Agent` | 阻断 Telegram 社群验证页诱导下载/终端执行 `Safeguard` 载荷及后续钱包读取 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_crypto_wallet_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_telegram_safeguard_bot_verification_lure`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_12mb_bloated_binary`, `adhoc_safeguard_loader_id`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
