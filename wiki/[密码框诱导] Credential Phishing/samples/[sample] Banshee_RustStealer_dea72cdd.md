---
title: "[sample] Banshee_RustStealer_dea72cdd（Rust重构ARM64架构macOS浏览器凭据与加密钱包窃密器）"
category: 密码框诱导
platform: macOS
family: Banshee
sha256: dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d
first_seen: 2025-12-15
parent_event: "[[[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dea72cdd7c9dfc49\dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip"
attack_surface: ["macos_native_stealer_binary", "macos_browser_credential_theft", "macos_crypto_wallet_theft"]
coercion_mechanisms: ["crypto_app_masquerade_filename"]
evasion_techniques: ["rust_arm64_rewrite", "adhoc_codesign_unsigned", "vm_and_debugger_detection", "process_killall_before_db_read"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, Banshee]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] Banshee_RustStealer_dea72cdd（Rust重构ARM64架构macOS浏览器凭据与加密钱包窃密器）

> **一句话核心结论**：2025-12-15 捕获的 Rust 原生重构 ARM64 macOS 窃密器 `crypto-win`（576 KB，Ad-Hoc 标识 `mac_os_stealer-0063b5638896729d`），覆盖 8 款主流浏览器凭据库与 7 款加密钱包，集成 VM/调试器检测与 `killall` 解锁数据库机制。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d` |
| 威胁家族 / 平台 | **Banshee** / macOS |
| 捕获日期（MalwareBazaar） | `2025-12-15` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测]] |
| 原始样本名 / 体积 | `crypto-win` / `576,192` 字节 |
| 本地样本实体路径 | [dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dea72cdd7c9dfc49/dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\dea72cdd7c9dfc49\dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.macho`) |
| 本地加密归档包（密码 `infected`） | [dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **Rust 原生工程实证**：Mach-O ARM64 二进制含 Ad-Hoc 临时签名（`flags=0x20002`，identifier `mac_os_stealer-0063b5638896729d`，无 Apple 开发者证书），保留完整 Rust 模块与开发者路径痕迹（`/Users/jacob/.rustup/...`、`src/browsers.rs`、`src/tools.rs`、`src/main.rs`、`Wallets::collect_wallet_data`、`system_info::get_system_info`）。
- **全量浏览器与钱包目标清单**：`src/browsers.rs` 依次扫描 Chrome、Firefox、Brave、Microsoft Edge、Vivaldi、Yandex、Opera、OperaGX 的 `Login Data`、`logins.json`、`Local State`、`Cookies`、`History`、`Autofills` 与 `Local Extension Settings`；钱包模块覆盖 Electrum、Guarda、Wasabi、Atomic、Ledger Live、Exodus 与 Coinomi。
- **反分析与文件锁规避**：内置 `VM Check`、`Debugger Check Result:` 与 `killall` 终止目标进程逻辑，并含加密前后大小统计日志及本地测试端口痕迹 `127[.]0[.]0[.]1:3030`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | Ad-Hoc 临时签名 ARM64 二进制同时静态包含 8 浏览器凭据路径与 7 加密钱包路径及 `mac_os_stealer` 符号 | **直接命中** |
| `HSDR` | 监测非浏览器进程批量读取 `Login Data`/`Local State`/钱包目录并调用 `killall` | **直接命中** |
| `page-tagger` / `3B-Agent` | 若由前置网页/假下载落地则可前置拦截；独立运行依赖 SG+HSDR | 协同 |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_browser_credential_theft`, `macos_crypto_wallet_theft`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`crypto_app_masquerade_filename`
- **对抗规避手法（`evasion_techniques`）**：`rust_arm64_rewrite`, `adhoc_codesign_unsigned`, `vm_and_debugger_detection`, `process_killall_before_db_read`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`
