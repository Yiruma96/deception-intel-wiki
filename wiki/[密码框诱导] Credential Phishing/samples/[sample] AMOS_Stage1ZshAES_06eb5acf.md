---
title: "[sample] AMOS_Stage1ZshAES_06eb5acf（2026-12-06 伪装更新日志的6分片AES-128-CTR内存解密Zsh加载器）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25
first_seen: 2026-12-06
parent_event: "[[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\06eb5acf1560bb7e\06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zsh"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zip"
attack_surface: ["macos_script_loader", "macos_fake_password_dialog_chain"]
coercion_mechanisms: ["benign_update_telemetry_camouflage"]
evasion_techniques: ["six_chunk_aes128_ctr_encryption", "octal_and_split_binary_name_obfuscation", "dynamic_arithmetic_key_derivation", "in_memory_zsh_eval"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] AMOS_Stage1ZshAES_06eb5acf（2026-12-06 伪装更新日志的6分片AES-128-CTR内存解密Zsh加载器）

> **一句话核心结论**：2026-12-06 最新 AMOS 第一阶段 Zsh 加载器（3,004 B），伪装成正常客户端更新记账脚本，通过八进制/拼接隐藏 `xxd`/`openssl`/`gunzip` 并将 6 段 AES-128-CTR 密文在内存中动态算钥解密执行，静态全文零敏感关键词。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25` |
| 威胁家族 / 平台 | **AMOS** / macOS |
| 捕获日期（MalwareBazaar） | `2026-12-06` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 原始样本名 / 体积 | `stage1_06eb5acf1560.zsh` / `3,004` 字节 |
| 本地样本实体路径 | [06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zsh](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/06eb5acf1560bb7e/06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zsh) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\06eb5acf1560bb7e\06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zsh`) |
| 本地加密归档包（密码 `infected`） | [06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **良性更新脚本拟态**：脚本顶部以 `# --- update bookkeeping ---` 注释伪装正常更新客户端，真实创建 `$HOME/Library/Caches/update_desdqt/last_check` 时间戳并打印 `channel: release, last check recorded`、`state saved`、`preflight ok` 等无害日志。
- **工具名碎片化隐藏**：不直接出现解密命令明文，而是拆分为 `v7p6='m'` + `qipn='d5'`、`uym3b=$(printf '\170\170\144')`（还原为 `xxd`）、`orlh='op'` + `rn34='enssl'`（`openssl`）及 `uh72='gu'` + `tvn4='nzip'`（`gunzip`）。
- **6 分片 AES-128-CTR 动态算钥**：载荷被切分并伪装成 `_build_tag`、`_license_salt`、`_feature_flags`、`_vendor_ref`、`_schema_id`、`_probe_salt` 六个配置项，利用 `_flavor`/`_channel`/`_page_size`/`_batch_n` 长度算术运算动态派生密钥参数，循环经 `xxd` + `openssl aes-128-ctr` 解密汇总至内存变量后交由子 Shell 解释执行，后续拉起 AMOS 假系统密码弹窗与钥匙串窃取链。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态脚本无 `osascript`/`Keychain`/C2 明文，纯关键词规则漏报率 100% | **静态盲区** |
| `HSDR` | 捕获 Shell 子进程链（`zsh` → `xxd`/`openssl` → 内存子 Shell → `osascript` 假密码框 / Keychain 读取） | **直接命中** |
| `3B-Agent` | 结合端侧运行时弹窗归属核验与前序网页 ClickFix/下载来源阻断假系统密码框 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_script_loader`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`benign_update_telemetry_camouflage`
- **对抗规避手法（`evasion_techniques`）**：`six_chunk_aes128_ctr_encryption`, `octal_and_split_binary_name_obfuscation`, `dynamic_arithmetic_key_derivation`, `in_memory_zsh_eval`
- **可解决分层（`solvable_layers`）**：`HSDR`, `3B-Agent`
