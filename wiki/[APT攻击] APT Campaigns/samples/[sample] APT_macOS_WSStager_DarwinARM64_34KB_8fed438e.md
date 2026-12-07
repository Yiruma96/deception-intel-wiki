---
title: "[sample] APT_macOS_WSStager_DarwinARM64_34KB_8fed438e（macOS ARM64超轻WebSocket阶段加载器ws_stager_darwin_arm64：34.6KB精简Ad-Hoc内存加载远控跳板）"
category: APT攻击
platform: macOS
family: WS-Stager-Darwin
sha256: 8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d
archive_sha256: 828c9cbde332e50f191380d369a768233e6db617b6cd75eca705b40bd39b0dbb
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8fed438ede573781\\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["macos_arm64_macho_payload", "low_footprint_binary"]
coercion_mechanisms: ["no_static_coercion_evidence"]
evasion_techniques: ["minimal_payload_footprint", "stripped_behavior_strings", "opaque_compiled_binary"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留.md"
deception_subtype: rat_loader_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_macOS_WSStager_DarwinARM64_34KB_8fed438e（macOS ARM64超轻WebSocket阶段加载器ws_stager_darwin_arm64：34.6KB精简Ad-Hoc内存加载远控跳板）

> **一句话画像**：本地 MalwareBazaar macOS 样本库捕获的 **34.6 KB 超轻量级 Apple Silicon WebSocket 阶段加载器**（`arm64` Ad-Hoc，代码签名 ID 直接保留工程构建名 **`ws_stager_darwin_arm64`**）：仅 34.6 KB 却专职通过 WebSocket 隧道从远端拉取并在内存展开大型二阶段远控后门（如 `VShell`/C2 植入体），极大降低一阶段落地体积与静态检测暴露面。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/Mach-O` / `WS-Stager-Darwin` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho` / `arm64` / `34,627` 字节 |
| 代码签名链 / CodeSign ID | `Ad-Hoc 临时签名` / `ws_stager_darwin_arm64` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8fed438ede573781/8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8fed438ede573781\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.zip`) |
| 挂载主事件档案 | [[[APT] VShell 跨平台Go远控后门macOS与Linux定向渗透及持久化驻留]] |

## 2. 实际攻击手法与静态逆向实证

- **红队/APT 模块化分阶段投递铁证**：内部 `LC_CODE_SIGNATURE` 明确写明 `ws_stager_darwin_arm64`，与同库 5.77 MB 全功能 `VShell` 形成“34 KB WebSocket 一阶段轻跳板 -> 内存加载大型后门”的现代 macOS APT 标准两段式投递架构。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_websocket_c2_stager, macos_apple_silicon_memory_loader`
  - 诱导/胁迫机制：`social_engineered_mac_command_or_installer_stager`
  - 规避与对抗特征：`minimal_34_6kb_arm64_websocket_stager, adhoc_codesign_ws_stager_darwin_arm64`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中含 `stager`/`beacon`/`implant` 特征构建名的无公证 Ad-Hoc 30 KB 级 ARM64 Mach-O。
  - **HSDR（高敏行为识别）**：实时阻断无公证轻量进程经 WebSocket 建立异常加密隧道并在内存映射执行二阶段 Mach-O 载荷。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 中 bin_beh 与 bin_certs 均为空数组，未提取到任何明文行为字符串或签名信息，SG 静态层缺乏可验证证据，故予以剔除。
- **落盘二进制精确校验**：`SHA-256 = 8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8fed438ede573781/8fed438ede5737818674b61f3b4459d78db56f9cd76c977d454d3b40f1312d7d.macho)

**实证复核摘要**：本地实测确认该样本为 34,627 字节的 64 位 ARM64 Mach-O 可执行文件（魔数 cffaedfe0c000001），SHA-256 与文件名哈希一致，磁盘落盘真实存在。但 ground_truth 中 bin_certs 与 bin_beh 均为空，既无法验证原报告所称的 Ad-Hoc 签名 ID ws_stager_darwin_arm64，也无法验证 WebSocket C2、VShell 二阶段加载等任何行为断言。该二进制处于无明文行为字符串的不透明状态，静态分析仅能覆盖元数据与行为边界，SG 层应剔除，原报告行为证据需重写或以实测字节为准。样本非良性误报，来自 MalwareBazaar 捕获池，保留于 APT 赛道但须降格证据口径。

**本地磁盘实测证据锚点**：
- 本地磁盘实体存在：实测 SHA-256 为 8fed438e…312d7d，与文件名哈希一致，体积 34,627 字节。
- 文件魔数 cffaedfe0c000001 对应 64 位小端 ARM64 Mach-O 头，确认 Apple Silicon 架构。
- 解包取证 JSON 中 bin_certs 与 bin_beh 均为空数组，未提取到任何签名或行为字符串。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD断言 Ad-Hoc 签名 ID 为 ws_stager_darwin_arm64，但 ground_truth 中 bin_certs 为空数组，无法验证任何代码签名信息。
- 原MD断言 WebSocket C2 隧道与 VShell 二阶段内存加载，但 ground_truth 中 bin_beh 为空数组，无任何行为字符串可佐证。
- 原MD将 SG 列入 solvable_layers，但实测无明文行为证据，该层在当前字节上不可用。
- 原MD标注编译器与运行时 binary_or_archive、静态行为命中 packed_or_container_payload，均无对应 ground_truth 字段支撑。
<!-- CLAUDE_AUDIT_END -->
