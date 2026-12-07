---
title: "[sample] AMOS_BrewImageTool_82a92b07（2026-12-06 冒充Homebrew组件brew.mxcl.image_tool+CoreGraphics 5.32MB加密窃密器）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99
first_seen: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\82a92b07c2ee9285\\82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.zip"
attack_surface: ["macos_native_binary", "fat_macho_payload"]
coercion_mechanisms: ["developer_tool_impersonation"]
evasion_techniques: ["unsigned_or_ad_hoc_signing", "universal_fat_bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic_macOS_Stealer_AMOS搜索广告假Homebrew与死循环系统密码框窃密.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样为 `cafebabe` 通用 Fat Mach-O，bin_certs 与 bin_beh 均为空，无证书链、无行为字符串，属编译期不透明二进制，SG 静态层不可解，原 MD 标注 SG 属过度声称（E7 命中）。
- **落盘二进制精确校验**：`SHA-256 = 82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/82a92b07c2ee9285/82a92b07c2ee9285fe7b11aae8f0fed1a2f954f371b748a8d05282e31002bf99.macho)

**实证复核摘要**：本地实样确为 5.32 MB 的 Mach-O Universal Fat 二进制，字节数与哈希同 MD 一致，但取证层仅能给出格式边界，无证书、无行为字符串可供静态核验。因此原 MD 所述冒充 Homebrew 的签名标识、CoreGraphics 链接及加密 Base64 载荷段均超出 ground_truth 可证范围，家族与假密码框行为只能依赖语料/事件层归属，不能当作字节实证。本样本应诚实降级为不透明二进制，剔除 SG 静态层，仅保留 HSDR 与 3B-Agent。

**本地磁盘实测证据锚点**：
- 实样 `82a92b07…2bf99.macho` 为 5,316,992 字节，magic `cafebabe00000002`，确认为 Mach-O Universal Fat，SHA-256 与 MD 一致。
- ground_truth 中 bin_certs 与 bin_beh 均为空数组：未提取到签名证书链，也未提取到任何行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称 Ad-Hoc 签名标识为 `brew.mxcl.image_tool` 并链接 CoreGraphics，但 ground_truth 的 bin_certs 为空，本地字节无法核验任何签名标识或链接库。
- 原 MD 声称存在大段高熵 Base64 加密载荷段，ground_truth 仅给出 fat 头 magic 与总体积，未提供段表或熵值层面的证据。
- 原 MD solvable_layers 含 SG，对不透明 Fat Mach-O 不成立，自动化 E7-SG-OVERCLAIM-OPAQUE-MACHO 已命中；E8 另提示 source_pool/parent 字段缺失待回填。
<!-- CLAUDE_AUDIT_END -->
