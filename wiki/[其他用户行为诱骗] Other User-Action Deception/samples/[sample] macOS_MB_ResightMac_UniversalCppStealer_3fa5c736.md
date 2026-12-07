---
title: "[sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736（本地MB库macOS实样resightmac：811KB C++双架构Ad-Hoc无明文窃密载荷）"
category: 密码框诱导
platform: macOS
family: ResightMac-Stealer
sha256: 3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e
archive_sha256: f5e57bd1222ba51039c761f6311f79f4f4de903e89787c1eeea8c0fd6184601a
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\3fa5c736efc543db\\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["unsigned_universal_fat_macho", "opaque_native_binary"]
coercion_mechanisms: ["no_verified_coercion_surface"]
evasion_techniques: ["stripped_behavior_strings", "no_signature_cert_chain"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_MB_ResightMac_UniversalCppStealer_3fa5c736（本地MB库macOS实样resightmac：811KB C++双架构Ad-Hoc无明文窃密载荷）

> **一句话画像**：本地 MalwareBazaar macOS 恶意库实样 **`resightmac`**（811.0 KB Universal Fat C++，`adhoc=True`、`id=resightmac`）：采用 `libc++` 双架构编译并对全部字符串、弹窗话术与外传域名做高强度隐藏（静态明文关键词零暴露），作为无开发者公证的中型原生窃密载荷配合社工引导在目标终端执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `ResightMac-Stealer` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho` / `Universal Fat` / `811,040` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `resightmac` |
| 编译器与运行时 / 静态行为命中 | `cpp` / `packed_or_container_payload` |
| 本地解包实体路径 | [3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3fa5c736efc543db/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\3fa5c736efc543db\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.zip`) |
| 挂载主事件档案 | [[[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场]] |

## 2. 实际攻击手法与静态逆向实证

- **中型无明文 C++ 双架构窃密器实证**：在 `169 KB`（`Odyssey`）至 `5.1 MB`（`AMOS`）之间补齐 `811 KB` 中等体积无明文 C++ 实样，进一步量化 2025–2026 macOS 窃密器静态脱敏比例——凸显运行期 `HSDR` 行为监控对静态加密载荷的不可替代性。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_unsigned_universal_fat_binary`
  - 诱导/胁迫机制：`fake_mac_utility_resightmac_masquerade`
  - 规避与对抗特征：`811kb_stripped_cpp_universal_fat, adhoc_codesign_resightmac_zero_cleartext`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：对来自外部下载/终端执行的无公证 Ad-Hoc Universal Fat 高熵 C++ 载荷提升风险权重。
  - **HSDR（高敏行为识别）**：在运行期捕获其调用 `osascript`/原生密码框、读取浏览器 SQLite 与钱包文件及压缩外传，完成动态兜底闭环。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_beh 为空、无任何明文行为字符串的原生 Mach-O，静态层无法形成有效检测特征，按零信任原则剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3fa5c736efc543db/3fa5c736efc543db373581f2e22addff05516fbc2b606fa04ff47488eae60f7e.macho)

**实证复核摘要**：实样为 811,040 字节的 Universal Fat Mach-O（cafebabe00000002，2 个架构切片），本地取证显示其无任何签名证书链，且未暴露任何行为字符串——弹窗文案、外传域名与文件路径均无明文，属典型不透明原生二进制。原报告所述 C++/libc++、Ad-Hoc 标识 resightmac、假工具诱骗话术与钥匙串窃密等属性均无法由 ground_truth 复核，静态分析边界止于文件头、签名空集与行为字符串空集。样本应保留但按不透明二进制口径重写：剔除 SG 层，仅保留行为侧可观测层（HSDR/3B-Agent），并删除未经字节验证的家族行为断言。

**本地磁盘实测证据锚点**：
- 魔数 cafebabe00000002 证实样本为 Universal Fat Mach-O 且 Fat 头声明 2 个架构切片，总大小 811,040 字节。
- bin_certs 为空数组：本地取证未提取到任何代码签名证书链，与无正式开发者签名/公证的判断相容。
- bin_beh 为空数组：行为字符串扫描零命中，弹窗话术、域名/URL 与文件路径均未以明文暴露。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称的 C++/libc++ 运行时、Ad-Hoc 签名标识 id=resightmac、假工具诱骗话术与钥匙串/凭据窃密语义，在 ground_truth 中均无对应证据：bin_certs 为空、bin_beh 为空，无法复核；fat 头仅能证实双架构切片，不能证实语言与行为。
- 原 MD 将 SG 列入可解层，但该样本为无明文行为特征的原生二进制，静态层不具备可检测面，与不透明二进制事实矛盾。
- 原 MD 的 fake_mac_utility_resightmac_masquerade 等话术缺少字节层依据，属推断性表述。
<!-- CLAUDE_AUDIT_END -->
