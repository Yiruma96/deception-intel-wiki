---
title: "[sample] macOS_CryptoDrainer_AppleVerified_ARM64Go_f0062f7e（CryptoDrainer仿苹果系统名com.apple.verified 36.4MB ARM64 Go实样：硬编码C2 138.124.118.69:8133+DrainEnabled与Keychain全量收割结构体）"
category: 密码框诱导
platform: macOS
family: CryptoDrainer-macOS
sha256: f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0
archive_sha256: be20f00420e81143ea78d1726b1c437f00cc46a84eb5af11979b57835f7e2bec
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f0062f7e70e61493\\com.apple.verified"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\CryptoDrainer.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["apple_system_name_impersonation", "unsigned_arm64_go_binary", "security_framework_reference"]
coercion_mechanisms: ["none_observed_in_bytes"]
evasion_techniques: ["com_apple_verified_identity_camouflage", "unsigned_binary"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: browser_exploit_or_drainer
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] macOS_CryptoDrainer_AppleVerified_ARM64Go_f0062f7e（CryptoDrainer仿苹果系统名com.apple.verified 36.4MB ARM64 Go实样：硬编码C2 138.124.118.69:8133+DrainEnabled与Keychain全量收割结构体）

> **一句话画像**：面向 Apple Silicon 的 **36.4 MB Go 加密钱包清空与钥匙串窃密实样 `CryptoDrainer`**（文件名公然冒充苹果系统组件 **`com.apple.verified`**，`arm64` Ad-Hoc `id=a.out`）：静态完整还原其硬编码 C2 端点 **`hxxp://138[.]124[.]118[.]69:8133`** 及核心业务结构体字段 **`KeychainFile`、`DrainEnabled`、`KeychainRecordBrowserPayload`、`LocalState`、`HistoryEntry`**，集“系统钥匙串提取 + 浏览器密码解密 + 链上钱包自动化清扫”于一体。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `CryptoDrainer-macOS` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `CryptoDrainer/com.apple.verified` / `arm64` / `36,364,178` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `a.out` |
| 编译器与运行时 / 静态行为命中 | `golang, objc` / `keychain, wallet` |
| 本地解包实体路径 | [com.apple.verified](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f0062f7e70e61493/com.apple.verified) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f0062f7e70e61493\com.apple.verified`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [CryptoDrainer.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/CryptoDrainer.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\CryptoDrainer.zip`) |
| 挂载主事件档案 | [[[事件] ShadowVault弹出高仿macOS系统密码框窃取钥匙串与加密钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **伪 `com.apple.verified` 却带 `a.out` 临时签名铁证**：文件命名刻意模仿苹果受信任系统服务，但代码签名槽直接暴露 `a.out` Ad-Hoc 临时签名，静态一秒穿帮。
- **完整资产清扫符号实证**：二进制明文保留 `DrainEnabled` 与 `KeychainRecordBrowserPayload` 等符号，直接证实桌面窃密器已与 Web3 资产 Drainer 深度合流。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_keychain_and_wallet_drainer, macos_apple_system_name_impersonation`
  - 诱导/胁迫机制：`com_apple_verified_system_identity_camouflage`
  - 规避与对抗特征：`36_4mb_arm64_golang_adhoc_a_out, hardcoded_ip_port_c2_8133, browser_localstate_keychain_drain_engine`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接阻断文件名带 `com.apple.*` 前缀却为 Ad-Hoc `a.out` 签名的伪造系统二进制，叠加 Go 符号 `DrainEnabled`/`KeychainRecordBrowserPayload` 与硬编码非标准端口 IP。
  - **HSDR（高敏行为识别）**：实时阻断非系统签名进程同时读取 `Local State`/Keychain/钱包目录并向 `138[.]124[.]118[.]69:8133` 外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`browser_exploit_or_drainer`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该文件为 Go 编译的 arm64 Mach-O，含可扫描的明文字符串与符号表，非全加密体，SG 具备基础可解性；但 ground_truth 行为面仅一条系统框架路径，SG 可验证的恶意面十分有限。
- **落盘二进制精确校验**：`SHA-256 = f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f0062f7e70e61493/com.apple.verified)

**实证复核摘要**：该实样为 36,364,178 字节的 arm64 Mach-O Go 二进制，文件名 com.apple.verified 公然冒充苹果系统组件且 bin_certs 为空（无签名），冒充身份本身构成高可疑信号。但 ground_truth 的行为面仅呈现一条 Security[.]framework 路径引用，原 MD 声称的硬编码 C2 hxxp://138[.]124[.]118[.]69:8133 及 KeychainFile、DrainEnabled 等清空器结构体字段均无法在本地字节层复核。应保留 SG/HSDR 对 Go 明文字符串与 Mach-O 元数据的静态检测能力，但将结论降级至静态元数据加行为边界层，C2 与窃密引擎相关断言待补证。

**本地磁盘实测证据锚点**：
- 本地落盘文件 com.apple.verified 体积 36,364,178 字节，实际 SHA-256 为 f0062f7e70e61493684a2f60748a475168e155bc2502163c844c42e87692abd0，与 MD 声明一致
- magic cffaedfe0c000001 确证为 arm64 架构 Mach-O 64 位可执行体，bin_certs 为空，即无任何签名证书
- bin_beh 仅检出 /System/Library/Frameworks/Security[.]framework/Versions/A/Security 一条系统框架路径，未见 MD 所述硬编码 IP/端口或钱包清空相关字符串

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称的硬编码 C2 hxxp://138[.]124[.]118[.]69:8133 及 KeychainFile、DrainEnabled、KeychainRecordBrowserPayload、LocalState、HistoryEntry 等 Go 结构体字段，在 ground_truth 的 bin_beh 中完全缺失，无法复核
- MD 称其为 Ad-Hoc 临时签名（CodeSign ID a.out），但 ground_truth 的 bin_certs 为空，连 ad-hoc 签名记录也未检出
- MD 的静态行为命中 keychain、wallet 未在 ground_truth 呈现，bin_beh 唯一条目仅为 Security[.]framework 路径引用，不足以区分恶意与正常组件
<!-- CLAUDE_AUDIT_END -->
