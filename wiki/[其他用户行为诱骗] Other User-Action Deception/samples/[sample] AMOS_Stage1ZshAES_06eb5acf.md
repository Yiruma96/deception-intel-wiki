---
title: "[sample] AMOS_Stage1ZshAES_06eb5acf（2026-12-06 伪装更新日志的6分片AES-128-CTR内存解密Zsh加载器）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25
first_seen: 2026-12-06
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\06eb5acf1560bb7e\\06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zsh"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zip"
attack_surface: ["macos_stage1_loader", "in_memory_shell_exec"]
coercion_mechanisms: ["fake_update_telemetry"]
evasion_techniques: ["six_chunk_aes128_ctr", "split_binary_name_obfuscation"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 3,004 字节脚本全文可读，但零敏感关键词、载荷整体以 AES-128-CTR 密文封装，SG 无静态命中面。
- **落盘二进制精确校验**：`SHA-256 = 06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/06eb5acf1560bb7e/06eb5acf1560bb7ef60a444b67e4cf6d8bd1e1a62dc16acbe2e181418b8a9b25.zsh)

**实证复核摘要**：样本为 AMOS 第一阶段 Zsh 加载器，静态全文可读而真实载荷封装于 AES-128-CTR 密文、运行时内存解密执行，属投递器行为边界，解密后内容不可静态核验；ground_truth 无任何 UI 密码框证据，按严苛口径从[密码框诱导]改判为静默窃密投递子轨。

**本地磁盘实测证据锚点**：
- 3,004 字节 zsh 脚本，printable_ratio=1.0 且 SHA-256 与 MD 一致，以 update bookkeeping 伪装，状态目录指向 $HOME/Library/Caches/update_desdqt 并内嵌大段 hex 特征串。
- 尾部以 ${uym3b}、${v7p6}${qipn} 等拼接变量名对 6 元素数组分片调用 openssl enc -d -aes-128-ctr 动态算钥解密，最终 `/bin/zsh -c "$_r"` 内存执行。

**自查纠偏记录（较旧版报告修正项）**：
- MD 归类为[密码框诱导]，但 ground_truth 的 urls 与 ui_pwd_hits 均为空且 has_pwd_input=false，无任何 UI 密码框证据，实为 AMOS 第一阶段投递加载器。
<!-- CLAUDE_AUDIT_END -->
