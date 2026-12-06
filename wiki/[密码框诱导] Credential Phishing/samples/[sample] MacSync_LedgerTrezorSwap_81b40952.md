---
title: "[sample] MacSync_LedgerTrezorSwap_81b40952（27KB AppleScript窃密+远程下载木马化Ledger Live与Trezor套件替换硬件钱包客户端）"
category: 密码框诱导
platform: macOS
family: MacSync
sha256: 81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78
archive_sha256: ec025989677fb41359f87b8de2f6cbc6279e13e3ad44d32a4b977a066f087a11
first_seen: 2025-2026
parent_event: "[[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]]"
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.zip"
attack_surface: ["macos_fake_password_dialog", "macos_hardware_wallet_app_replacement", "macos_keychain_theft"]
coercion_mechanisms: ["osascript_hidden_password_dialog_lure", "trojanized_ledger_trezor_seed_phrase_trap"]
evasion_techniques: ["app_bundle_supply_chain_local_swap", "osalogging_zip_staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacSync]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] MacSync_LedgerTrezorSwap_81b40952（27KB AppleScript窃密+远程下载木马化Ledger Live与Trezor套件替换硬件钱包客户端）

> **一句话核心结论**：27.4 KB 高危害 MacSync AppleScript 实样，在弹出隐藏密码框窃取钥匙串与浏览器外，硬编码 `jmpbowl[.]space/ledger/<sha>` 与 `/trezor/<sha>` 接口，下载木马化 **Ledger Live** 与 **Trezor Suite** 客户端替换本机正版硬件钱包程序以套取 24 词助记词。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78` |
| 威胁家族 / 平台 | **MacSync** / macOS |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 归档内文件名 / 体积 | `81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.sh` / `27,382` 字节 |
| 载荷形态 / 签名链 | `Script/Text` / `无签名/脚本` (`id=N/A`) |
| 静态行为特征命中 | `app_data_harvest, browser_or_wallet_theft, keychain_theft, macsync_osalogging_template, osascript_hidden_pwd_dialog, remote_stage_fetch` |
| 本地样本实体路径 | [81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\81b40952955a000d73cf1393e83ecccc338a7f84277224ba9cb63210ac3a1e78.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **硬件钱包本地客户端调包实证**：脚本除常规 `filesizer`、`osascript_hidden_pwd_dialog`、`keychain_theft` 与 `macsync_osalogging_template` 外，明确内嵌两条硬件钱包替换端点：`hxxps://jmpbowl[.]space/ledger/1594300ef576e489...` 与 `hxxps://jmpbowl[.]space/trezor/1594300ef576e489...`。
- **二次钓鱼闭环**：待受害者后续打开被静默替换的“官方” Ledger/Trezor 桌面端时，假客户端会以“固件同步失败”为由诱导输入冷钱包助记词，实现绕过硬件签名的资产清空。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态检出 `osascript` 隐藏密码框 + `osalogging.zip` + 远端下载 `/ledger/` 与 `/trezor/` 替换包 | **直接命中** |
| `HSDR` | 强拦截非官方更新进程覆盖 `/Applications/Ledger Live.app` 或 `Trezor Suite.app` 并监控假密码弹窗 | **直接命中** |
| `3B-Agent` | 对钱包类应用运行期突然索要 12/24 词完整助记词或未公证签名变更弹出硬阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_fake_password_dialog`, `macos_hardware_wallet_app_replacement`, `macos_keychain_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`osascript_hidden_password_dialog_lure`, `trojanized_ledger_trezor_seed_phrase_trap`
- **对抗规避手法（`evasion_techniques`）**：`app_bundle_supply_chain_local_swap`, `osalogging_zip_staging`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `3B-Agent`
