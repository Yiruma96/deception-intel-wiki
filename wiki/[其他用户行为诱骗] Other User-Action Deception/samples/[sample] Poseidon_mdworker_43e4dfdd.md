---
title: "[sample] Poseidon_mdworker_43e4dfdd（冒充Spotlight进程mdworker_shared的Universal Fat窃密载荷）"
category: 密码框诱导
platform: macOS
family: Poseidon
sha256: 43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b
first_seen: 2026-07-14
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\43e4dfdd3c1295e5\\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.zip"
attack_surface: ["fat_macho_universal_binary", "opaque_macos_payload"]
coercion_mechanisms: ["none_statically_verified"]
evasion_techniques: ["universal_fat_binary", "no_cleartext_behavior_strings"]
solvable_layers: ["HSDR", "3B-Agent", "Out-of-Scope-UI-Boundary"]
tags: [实测在野样本, 个案逆向剖析, 密码框诱导, Poseidon]
created: 2026-12-06
updated: 2026-12-06
track: 其他用户行为诱骗
source_pool: live_malwarebazaar
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent, Out-of-Scope-UI-Boundary` — 实测 bin_certs 与 bin_beh 均为空，431KB Fat Mach-O 无任何明文行为字符串，SG 静态层无内容可解，原报告标注 SG 属对不透明二进制的过度声称，应剔除。
- **落盘二进制精确校验**：`SHA-256 = 43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/43e4dfdd3c1295e5/43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b.macho)

**实证复核摘要**：本地实测仅能确认该样本为 431,696 字节的双架构 Universal Fat Mach-O（magic cafebabe00000002），SHA-256 与文件名一致，且 bin_certs 与 bin_beh 均为空，未取得任何证书或可读行为字符串。原报告关于 _popen/_system 符号暴露、高度加密字符串、Ad-Hoc 签名及假密码弹窗链的描述均无法在本地字节中验证。按零信任口径，该二进制处于不透明行为层，静态可解性仅剩哈希与文件格式，SG 静态层应剔除，诱骗 UI 层标记为越界不可解。

**本地磁盘实测证据锚点**：
- 本地实体存在，大小 431,696 字节，magic 为 cafebabe00000002，属双架构 Universal Fat Mach-O 容器。
- 实测 SHA-256 为 43e4dfdd3c1295e54a2704158c50e1ce5913f8d700790441367cba8abe07195b，与文件名一致。
- 字节级提取结果 bin_certs=[]、bin_beh=[]，未获得任何证书信息或可读行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称『高度加密字符串，仅暴露 _popen/_system 符号』，但 ground_truth 的 bin_beh 为空，未提取到任何符号或字符串证据，该细节不可验证。
- 原 MD 声称 Ad-Hoc 临时签名，但实测 bin_certs 为空数组，签名与证书信息均未取得。
- 原 MD 将 SG 列为可解层，与 Mach-O 无明文行为字符串的实测事实冲突，属静态能力过度声称（对应 E7-SG-OVERCLAIM-OPAQUE-MACHO）。
- 原 MD 的『假密码弹窗链』攻击面标签源自事件层推断，样本字节中无对应明文 UI 证据；frontmatter 亦缺 source_pool 字段（E8-MISSING-SOURCE-POOL）。
<!-- CLAUDE_AUDIT_END -->
