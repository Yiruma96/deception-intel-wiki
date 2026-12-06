---
title: "[sample] MacStealer_SteamTelegramDualDDR_e2b2f428（101KB Universal Fat窃密器集成Steam主页+Telegram双死信箱解析C2）"
category: 密码框诱导
platform: macOS
family: MacStealer-DualDDR
sha256: e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a
archive_sha256: ad2518573824ca0755bb014df73b68cc4ddfc87c984415741cfa2d02e82e89d1
first_seen: 2025-2026
parent_event: "[[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.zip"
attack_surface: ["macos_native_stealer_binary", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["clickfix_or_pirated_game_delivery"]
evasion_techniques: ["steam_profile_dead_drop_resolver", "telegram_bot_dead_drop_resolver", "universal_fat_adhoc_ubf", "launchd_persistence"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DualDDR]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacStealer_SteamTelegramDualDDR_e2b2f428（101KB Universal Fat窃密器集成Steam主页+Telegram双死信箱解析C2）

> **一句话核心结论**：101 KB Universal Fat macOS 窃密加载器（Ad-Hoc 标识 `3becfb33...UBF-5555...`），罕见同时集成 **Steam 社区个人主页**（`steamcommunity[.]com/id/phefuckxia`）与 **Telegram 机器人**（`t[.]me/phefuckxiabot`）双死信箱（DDR）动态解析活动 C2，随后拉起 `osascript` 假密码框并写入持久化。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a` |
| 威胁家族 / 平台 | **MacStealer-DualDDR** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |
| 归档内文件名 / 体积 | `e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.macho` / `101,536` 字节 |
| 载荷形态 / 签名链 | `Mach-O Universal Fat` / `Ad-Hoc 临时签名` (`id=3becfb33490122224b7328caaad4b324UBF-5555494403fb7250d3a63a2ba2e004bb98ebff1d`) |
| 静态行为特征命中 | `launchd_persist, osascript, remote_stage_fetch` |
| 本地样本实体路径 | [e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\e2b2f42878dbbb41e09cd46f2495d8e645abe352e69f48c122e046d0c5d3b82a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **跨平台双死信箱抗查封架构**：静态提取出两条高信誉合法社交平台解析地址 `hxxps://steamcommunity[.]com/id/phefuckxia` 与 `hxxps://t[.]me/phefuckxiabot`，任何一方被封仍可经另一渠道恢复 C2 寻址。
- **双架构轻量外联**：链接 `libcurl.4.dylib`，静态命中 `osascript`、`launchd_persist` 与 `remote_stage_fetch`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc Universal Fat 二进制同时内置 `steamcommunity.com/id/*` + `t.me/*` + `osascript` + `LaunchAgents` | **直接命中** |
| `HSDR` | 监测非游戏/聊天进程请求 Steam/Telegram 页面解析文本后立即派生 `osascript` 密码框 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`clickfix_or_pirated_game_delivery`
- **对抗规避手法（`evasion_techniques`）**：`steam_profile_dead_drop_resolver`, `telegram_bot_dead_drop_resolver`, `universal_fat_adhoc_ubf`, `launchd_persistence`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
