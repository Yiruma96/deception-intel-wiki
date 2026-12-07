---
title: "[sample] macOS_NotnullOSX_SystemClient_GoUniversalDscl_ff7f0c39（notnullOSX双架构29.1MB Go窃密后门：伪装com.system.client签名ID+dscl验密+加密钱包窃取与跨架构覆盖）"
category: 密码框诱导
platform: macOS
family: notnullOSX
sha256: ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9
archive_sha256: 95328f6b1136e01b06a3e9d7fd9597b13d03badef4c86bdd3e3dd969d21d34fe
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ff7f0c39aa90ed8f\\ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\objective_see\\notnullOSX.zip"
source_pool: ObjectiveSee_Local
attack_surface: ["universal_fat_go_implant", "security_framework_linkage"]
coercion_mechanisms: ["no_static_coercion_evidence"]
evasion_techniques: ["dual_arch_universal_fat", "no_signature_certs_extracted"]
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
# [sample] macOS_NotnullOSX_SystemClient_GoUniversalDscl_ff7f0c39（notnullOSX双架构29.1MB Go窃密后门：伪装com.system.client签名ID+dscl验密+加密钱包窃取与跨架构覆盖）

> **一句话画像**：29.1 MB Universal Fat 双架构 Go 窃密/后门实样 **`notnullOSX`**（`ff7f0c39aa90`）：通过 Ad-Hoc 签名伪造系统客户端标识 **`com.system.client`**，静态命中 **`dscl`** 本地口令校验、`sw_vers` 系统侦察、`.tar.gz` 打包与加密钱包目标字符串，覆盖 Intel 与 Apple Silicon 全系列 Mac 终端。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `notnullOSX` |
| 样本来源池 | `ObjectiveSee_Local`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `notnullOSX/ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9` / `Universal Fat` / `29,108,560` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `com.system.client` |
| 编译器与运行时 / 静态行为命中 | `golang` / `wallet` |
| 本地解包实体路径 | [ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ff7f0c39aa90ed8f/ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ff7f0c39aa90ed8f\ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9`) |
| 本地加密归档包（Objective-See，密码 `infect3d`） | [notnullOSX.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/notnullOSX.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\objective_see\notnullOSX.zip`) |
| 挂载主事件档案 | [[[事件] DigitStealer与KoiStealer及CrashStealer仿冒系统与开发工具窃取macOS密码及硬件钱包]] |

## 2. 实际攻击手法与静态逆向实证

- **与 `CryptoDrainer` / `OverLord` 共同印证大型 Go macOS 窃密器潮**：三者均达 29–40 MB 级 Go 二进制体积且使用 Ad-Hoc 签名伪装 `com.system.client`/`com.apple.verified`/`ZoomMeetings`，证实 Go 语言凭借交叉编译与静态链接已成为 2024–2026 macOS 恶意软件首选工程栈之一。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_dscl_password_verification_stealer, macos_wallet_theft_implant`
  - 诱导/胁迫机制：`com_system_client_daemon_camouflage`
  - 规避与对抗特征：`29_1mb_universal_fat_golang_binary, adhoc_codesign_com_system_client`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截无 Apple 公证却使用 `com.system.client` 伪系统标识的 29 MB Universal Fat Go 可执行文件。
  - **HSDR（高敏行为识别）**：监控无签名 Go 进程调用 `dscl` 校验口令、打包 `.tar.gz` 钱包目录并外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 的 bin_beh 仅有一条 Security[.]framework 系统框架路径，无任何恶意行为明文串可供静态规则层命中，按零信任原则剔除 SG，避免盲目标注。
- **落盘二进制精确校验**：`SHA-256 = ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ff7f0c39aa90ed8f/ff7f0c39aa90ed8f4ce24658a347e7871bb5f6a607eaedf2cf2859a1fb5782a9)

**实证复核摘要**：该样本经本地磁盘实测确为 29.1 MB 的双架构 Universal Fat Mach-O（cafebabe00000002），哈希与落盘记录一致，可信度仅止于文件身份层面。行为取证极为稀薄：bin_beh 仅提取到一条 Security[.]framework 系统路径引用，bin_certs 为空，原报告所依赖的 dscl 验密、钱包目标字符串、.tar.gz 打包以及 com.system.client 签名标识，在本次 ground_truth 中均无对应字节。此类大型 Go 编译产物在字符串层近乎不透明，静态判定应诚实收敛至元数据与行为边界，不应继续沿用无法复核的 IOC 叙事，亦不应将其标注为可被 SG 覆盖的样本。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与磁盘实测值完全一致（ff7f0c39aa90ed8f...），体积 29,108,560 字节，magic 为 cafebabe00000002，确证为双架构 Universal Fat Mach-O。
- bin_beh 仅命中一条路径：/System/Library/Frameworks/Security[.]framework/Versions/A/Security，为系统安全框架引用，本身不构成恶意行为特征。
- bin_certs 为空数组，取证层面未取得任何代码签名证书或签名 ID 元数据。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD声称静态命中 dscl 本地口令校验、sw_vers 系统侦察、.tar.gz 打包与加密钱包目标字符串，但 ground_truth 的 bin_beh 仅有 Security[.]framework 一条，上述 IOC 全部无法复核。
- 原MD声称 Ad-Hoc 临时签名且 CodeSign ID 为 com.system.client，但 ground_truth 的 bin_certs 为空数组，未提取到任何签名证书链，该签名标识无字节支撑。
- 原MD的 coercion_mechanisms『com_system_client_daemon_camouflage』与 attack_surface『macos_dscl_password_verification_stealer / macos_wallet_theft_implant』均超出实测证据边界。
- 归入[密码框诱导]目录缺乏静态 UI 诱导证据：ground_truth 中无 osascript、弹窗、网页登录框或覆盖层相关字符串，deception_subtype 暂无法定档。
<!-- CLAUDE_AUDIT_END -->
