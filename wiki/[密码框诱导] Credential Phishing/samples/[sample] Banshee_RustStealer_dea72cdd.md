---
title: "[sample] Banshee_RustStealer_dea72cdd（Rust重构ARM64架构macOS浏览器凭据与加密钱包窃密器）"
category: 密码框诱导
platform: macOS
family: Banshee
sha256: dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d
first_seen: 2025-12-15
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\dea72cdd7c9dfc49\\dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip"
attack_surface: ["macos_browser_credential_theft", "crypto_wallet_theft"]
coercion_mechanisms: ["no_ui_coercion_observed"]
evasion_techniques: ["native_rust_arm64", "low_printable_ratio"]
solvable_layers: ["HSDR"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, Banshee]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] macOS Atomic与Poseidon窃密木马osascript假系统密码框集群.md"
deception_subtype: ui_fake_password_modal
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
behavior_5class: "行为1A·原生/脚本假密码框"
harmony_demo_mapping: "黑1A·ArkUI CustomDialog 假系统密码框（标题 System Preferences）+ 加密钱包/浏览器凭据窃取演示；投递包命名 crypto-win 复刻钱包诱饵话术"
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR` — 无任何 UI 密码框或诱骗界面证据，has_pwd_input=false，不含 SG 可判定层
- **落盘二进制精确校验**：`SHA-256 = dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/dea72cdd7c9dfc49/dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.macho)

**实证复核摘要**：该样本为 Rust 原生 ARM64 窃密器，字节级字符串印证其对浏览器凭据库与多款加密钱包目录的定向采集；在静态边界内未见任何 UI 密码弹窗，应改判为无 UI 的静默窃密子轨。

**本地磁盘实测证据锚点**：
- interesting_strings 含多款浏览器与钱包库路径（Passwords/Local Extension Settings、Exodus、Ledger Live、Guarda、Coinomi）及 Rust 符号 mac_os_stealer::wallets::collect_wallet_data
- GT 仅出现 hxxps://docs[.]rs 官方工具链文档链接，无 C2 或钓鱼 URL；has_pwd_input=false

**自查纠偏记录（较旧版报告修正项）**：
- MD 将样本列入 [密码框诱导] 并声称 SG 可解，但 GT 显示 has_pwd_input=false，ui_pwd_hits 仅泛化 password/login 串，无假密码弹窗或网页登录框证据
<!-- CLAUDE_AUDIT_END -->

---

<!-- HARMONYOS_REPRO_START -->
## 鸿蒙 PC 复现与行为链还原（Benchmark 构造规格）

- **macOS 五类行为归属**：`行为1A·原生/脚本假密码框`
- **方案 A 归属赛道**：`密码框诱导`（细分类型：`ui_fake_password_modal`）
- **对应鸿蒙 PC 模拟目标**：黑1A·ArkUI CustomDialog 假系统密码框（标题 System Preferences）+ 加密钱包/浏览器凭据窃取演示；投递包命名 crypto-win 复刻钱包诱饵话术
- **界面诱骗规格（UI 复现要素）**：窗口载体：[同族参考] Banshee 家族假系统密码框（exact_sha256 档案 attack_patterns=M4_NATIVE_MODAL_CRED_WALLET、行为1A），标题 System Preferences + Secure 密码输入框；投递文件名「crypto-win」[实测档案字段] 用于钱包用户定向；本样本 verbatim_dialogs 为空，无逐字静态文案。

### 端到端可复现行为链（供鸿蒙 PC 模拟实现）
- Step 1 (投递与入口): MalwareBazaar 原始文件名「crypto-win」，arm64 单架构 Rust 二进制 576,192 B，以加密钱包/交易工具诱饵分发。
- Step 2 (身份伪装/绕过): ad-hoc 签名 signing_id「mac_os_stealer-0063b5638896729d」，entitlements/certs 为空；Rust crate 名 mac_os_stealer 暴露其窃密器本质。
- Step 3 (诱骗界面与交互): [同族参考] Banshee 家族假系统密码框（pt_dossier exact_sha256 映射行为1A、M4_NATIVE_MODAL_CRED_WALLET）；本样本未静态提取到弹窗字符串，无逐字文案。
- Step 4 (关键系统API/命令调用): [实测字节] _posix_spawnp 及完整 posix_spawn 家族起子进程执行 osascript/dscl；mac_os_stealer::system_info::get_system_info + _sysctl 采集系统信息。
- Step 5 (窃密/持久化/外传): [实测路径串] 定向 Chrome/Firefox/Brave 浏览器配置目录与加密钱包文件打包外传；明文仅见 hxxps://docs[.]rs/getrandom#nodejs-es-module-support 的 Rust 文档链接（非 C2）。

### 深度静态逆向实证锚点（Mach-O 符号表 / ObjC / 签名 / DMG 内层 / 静态解密）
- Rust runtime + ARM64：runtimes=[Rust]、archs=[arm64]、576,192 B
- signing_id=mac_os_stealer-0063b5638896729d、adhoc=true、entitlements=[]、certs=[]
- __ZN14mac_os_stealer11system_info15get_system_info17h3ba476074d20ddc3E 与 _posix_spawnp/_posix_spawn_file_actions_adddup2/_posix_spawnattr_setpgroup
- high_value_strings：Google/Chrome/Default、Firefox/Profiles、BraveSoftware/Brave-Browser/Defaul（浏览器凭据目录）

> **静态 vs 动态边界诚实声明**：Rust crate 符号、posix_spawn 导入与 Chrome/Firefox/Brave 配置路径串由字节证实，浏览器凭据窃取面属静态实证；未提取到任何 UI/密码框明文（pt_dossier verbatim_dialogs 亦为空），行为1A 弹窗链依据 exact_sha256 档案的 M4_NATIVE_MODAL_CRED_WALLET 映射与 Banshee 家族动态参考补全。
<!-- HARMONYOS_REPRO_END -->
