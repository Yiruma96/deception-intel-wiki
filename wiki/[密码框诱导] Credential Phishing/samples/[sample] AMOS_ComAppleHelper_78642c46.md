---
title: "[sample] AMOS_ComAppleHelper_78642c46（2026-12-06 6.83MB伪造com.apple.helper标识+大块Base64密文段Universal Fat）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d
first_seen: 2026-12-06
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\78642c461ed5447a\\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip"
attack_surface: ["macos_native_binary", "fat_macho_payload"]
coercion_mechanisms: ["apple_namespace_masquerade"]
evasion_techniques: ["unsigned_or_ad_hoc_signing", "universal_fat_bloat"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, AMOS]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
deception_subtype: ui_fake_password_modal
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] AMOS_ComAppleHelper_78642c46（2026-12-06 6.83MB伪造com.apple.helper标识+大块Base64密文段Universal Fat）

> **一句话核心结论**：2026-12-06 最新 AMOS 原生二进制（6.83 MB Universal Fat），在 Ad-Hoc 临时签名中直接伪造苹果官方命名空间标识 `com.apple.helper`，主体内嵌大段高熵 Base64 加密载荷块规避静态明文规则。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d` |
| 威胁家族 / 平台 | **AMOS** / macOS |
| 捕获日期（MalwareBazaar） | `2026-12-06` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |
| 原始样本名 / 体积 | `macho_78642c461ed5.bin` / `6,825,904` 字节 |
| 文件类型 / 签名状态 | `Mach-O Universal Fat` / `adhoc=True`, `id=com.apple.helper` |
| 本地样本实体路径 | [78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/78642c461ed5447a/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\78642c461ed5447a\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho`) |
| 本地加密归档包（密码 `infected`） | [78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **苹果系统标识强伪冒**：CodeDirectory 标识符填报 `com.apple.helper` 却为 Ad-Hoc 临时签名（`adhoc=True`, `certs=[]`），链接 `CoreServices` 与 `libc++`。
- **大块 Base64 加密段对抗静态特征**：6.83 MB 载荷内密集分布大量高熵 Base64 密文块，将假密码弹窗脚本与外传配置推迟至运行期内存中解密执行。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `com.apple.*` 保留命名空间与 Ad-Hoc 零证书状态绝对矛盾 + 高熵密文块膨胀 | **直接命中** |
| `HSDR` | 运行期解密触发假系统密码弹窗及钥匙串/钱包遍历时实时阻断 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`apple_system_helper_id_masquerade`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_com_apple_helper_adhoc_id`, `large_base64_encrypted_payload_sections`, `universal_fat_6mb_padding`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`ui_fake_password_modal`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 实样同为 `cafebabe` 通用 Fat Mach-O，bin_certs 与 bin_beh 均为空，无签名证书与行为字符串，属编译期不透明二进制，SG 静态层不可解，原 MD 的 SG 声称不成立（E7 命中）。
- **落盘二进制精确校验**：`SHA-256 = 78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/78642c461ed5447a/78642c461ed5447adfd63df670e79e90c2e66c0c54023cdd0056488b0909af9d.macho)

**实证复核摘要**：本地实样为 6.83 MB 的 Mach-O Universal Fat，哈希与体积同 MD 相符，但取证结果仅含文件头 magic，没有任何证书或行为字符串。原 MD 所述伪造 `com.apple.helper` 苹果命名空间标识及大块 Base64 密文段均无法由 ground_truth 佐证，属超出静态边界的推断；其 AMOS 家族与假密码框行为归属依赖语料与母事件，须明确标注为未字节验证。据此剔除 SG 静态层，诚实保留 HSDR 与 3B-Agent，并将分析深度标为不透明二进制行为边界。

**本地磁盘实测证据锚点**：
- 实样 `78642c46…af9d.macho` 为 6,825,904 字节，magic `cafebabe00000002`，确认为 Mach-O Universal Fat，SHA-256 与 MD 一致。
- ground_truth 的 bin_certs 与 bin_beh 均为空数组：无证书链、无行为字符串，静态分析只能停留在格式与体积层面。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称 Ad-Hoc 标识为 `com.apple.helper`，但 ground_truth 的 bin_certs 为空，本地字节无法核验该标识或任何签名状态。
- 原 MD 标题所称『大块 Base64 密文段』在 ground_truth 中无段级/熵值证据支撑，仅可确认 fat 头与 6.83 MB 体积。
- 原 MD solvable_layers 含 SG，与不透明 Fat Mach-O 的实际可解边界不符；E8 提示 source_pool/parent 字段缺失，需回填元数据。
<!-- CLAUDE_AUDIT_END -->
