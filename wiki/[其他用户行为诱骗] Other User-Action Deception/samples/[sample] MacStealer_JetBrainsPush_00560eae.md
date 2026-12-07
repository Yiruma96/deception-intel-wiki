---
title: "[sample] MacStealer_JetBrainsPush_00560eae（冒充io.jetbrains.push开发者工具的848KB全加密Universal Fat窃密载荷）"
category: 密码框诱导
platform: macOS
family: MacStealer-DevTarget
sha256: 00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa
archive_sha256: 55080940a9d08beeb13f25bccda49ee9f3763c80ac2db35e85a50363327ab160
first_seen: Historical/LocalPool
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\00560eaec8e7b170\\inner_extracted\\00560eae_00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip"
attack_surface: ["macos_universal_fat_binary", "encrypted_string_table", "high_entropy_payload_blob"]
coercion_mechanisms: ["none_observable_in_static"]
evasion_techniques: ["compile_time_string_encryption", "universal_fat_binary", "no_embedded_certificate_chain"]
solvable_layers: ["HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, macOS, 密码框诱导, MacStealer-DevTarget]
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
# [sample] MacStealer_JetBrainsPush_00560eae（冒充io.jetbrains.push开发者工具的848KB全加密Universal Fat窃密载荷）

> **一句话核心结论**：面向 macOS 开发者的 848 KB Universal Fat 窃密二进制，在 Ad-Hoc 临时签名中伪造知名 IDE 厂商标识 `io.jetbrains.push` 却无任何 JetBrains 合法证书链，静态字符串全面加密以对抗静态扫描。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256 | `00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa` |
| 归档包 SHA-256 / 体积 | `55080940a9d08beeb13f25bccda49ee9f3763c80ac2db35e85a50363327ab160` / `848,029` 字节（含 `1` 项） |
| 威胁家族 / 平台 / 来源池 | **MacStealer-DevTarget** / macOS / `MalwareBazaar_LocalMac` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |
| 归档内核心路径 | `00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.macho` |
| Mach-O 架构 / 签名链 | `Universal Fat` / `Ad-Hoc 临时签名` (`id=io.jetbrains.push`) |
| 静态命中行为特征 | `encrypted_or_minimal_static_strings` |
| 本地实体归档路径（密码 `infected`） | [00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/00560eaec8e7b170/inner_extracted/00560eae_00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\00560eaec8e7b170\inner_extracted\00560eae_00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.macho`) |

## 2. 实测逆向证据与攻击手法剖析

- **开发者生态精准冒名**：CodeDirectory 标识符刻意填报为 `io.jetbrains.push`，但签名标志位呈 Ad-Hoc 临时签名（`adhoc=True`，`certs=[]`），与 JetBrains 官方公证签发证书形成绝对矛盾。
- **全字符串编译期加密**：848,029 字节双架构 C++ 二进制仅暴露 `CoreFoundation`、`libSystem.B.dylib` 与 `libc++.1.dylib`，静态常规窃密特征串命中数为 0，属于典型编译期混淆/加密壳 macOS 窃密器。
- **端侧防御意义**：印证“品牌标识声明 ≠ 合法签发链”——在 `SG` 层只需核验 `io.jetbrains.*` 等高价值开发者/系统前缀与 TeamID 绑定表即可零误报识别伪冒，同时在 `HSDR` 层拦截其运行期密码框与钥匙串访问。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `io.jetbrains.*` 品牌前缀与 Ad-Hoc 零证书状态强冲突（身份伪冒） | **直接命中** |
| `HSDR` | 运行期解密触发假系统密码弹窗或扫描浏览器/SSH/钥匙串凭据时硬拦截 | **核心拦截层** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`macos_native_stealer_binary`, `macos_fake_password_dialog_chain`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`jetbrains_developer_tool_impersonation`
- **对抗规避手法（`evasion_techniques`）**：`universal_fat_binary`, `adhoc_spoofed_jetbrains_id`, `compile_time_string_encryption`
- **可解决分层（`solvable_layers`）**：`HSDR`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 剔除 SG：字符串表经编译期加密，仅残留单条高熵不可读 blob，无 URL、证书或 UI 明文可供静态判定。
- **落盘二进制精确校验**：`SHA-256 = 00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/00560eaec8e7b170/inner_extracted/00560eae_00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa.macho)
- **容器解包修正 (E1/E2)**：已从原归档解出精确内层载荷（`point_to_extracted_inner`），`local_sample_path` 现与 `sha256` 逐字节一致。

**实证复核摘要**：该样本为 1,232,048 字节的 Universal Fat Mach-O，字节级 SHA-256 与声明一致，但二进制内仅残留一条高熵 Base64 样不可读字符串，`urls` 与 `certs` 均为空，表明字符串表经编译期加密或剥离。原报告所述 `io[.]jetbrains[.]push` Ad-Hoc 签名标识、原生假密码弹窗链及 SG 可解层，在 ground_truth 中均无对应可验证载体，且 848 KB 系归档而非载荷体积。静态侧仅能确认胖二进制结构与字符串加密事实，行为归因须交由 HSDR 与 3B-Agent 动态侧完成。

**本地磁盘实测证据锚点**：
- 本地磁盘实测 SHA-256 为 `00560eaec8e7b1700da1e1747c09cf35222ed881df33864338a3da6efaddeafa`，与 MD 声明一致；文件大小 1,232,048 字节，magic `cafebabe00000002` 证实为 Universal Fat Mach-O。
- 解包归档仅含 1 个成员，`bin_certs` 为空数组，未提取到任何签名证书或证书链。
- `bin_beh` 仅命中单条高熵 Base64 样字符串 `3DsU1KWas2OyuF2i…H64sDn6ty`，`urls` 为空，表明静态字符串经加密或剥离处理。

**自查纠偏记录（较旧版报告修正项）**：
- 标题以 848 KB 描述核心载荷，实测 inner Mach-O 为 1,232,048 字节（约 1.2 MB）；848,029 字节实为 zip 归档体积，载荷与归档体积口径被混淆。
- MD 声称 Ad-Hoc 签名标识 `io[.]jetbrains[.]push`，但 ground_truth 的 `bin_certs` 为空数组，无任何证书链或 CodeDirectory 佐证。
- MD 声称 `macos_fake_password_dialog_chain` 及原生 UI 假密码弹窗，但 `bin_beh` 仅一条高熵字符串，无任何 UI、密码框或网络行为字符串支撑。
- MD 将 SG 列入 solvable_layers，但字符串已加密，SG 静态层实际不可解。
<!-- CLAUDE_AUDIT_END -->
