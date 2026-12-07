---
title: "[sample] APT_LightSpy_2025Feb_ShellCommandFramework_59d1a108（2025-02-18 LightSpy APT iOS/macOS模块化远控插件ShellCommand.framework.zip：1.30MB独立远程命令执行框架）"
category: APT攻击
platform: iOS
family: LightSpy-APT
sha256: 59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa
archive_sha256: cd6d5cb3240111739bdfe7995863fbbc7ca6b0200920bdaaaac9f71f500ad251
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\59d1a108b96ac3f2\\59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["ios_modular_framework", "bundled_unix_shell_utilities", "remote_command_execution_surface"]
coercion_mechanisms: ["no_user_facing_coercion_verified", "post_compromise_stage2_plugin"]
evasion_techniques: ["modular_framework_plugin_architecture", "dual_use_gnu_coreutils_bundling", "apple_distribution_certificate_signing"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-34
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_LightSpy_2025Feb_ShellCommandFramework_59d1a108（2025-02-18 LightSpy APT iOS/macOS模块化远控插件ShellCommand.framework.zip：1.30MB独立远程命令执行框架）

> **一句话画像**：**2025-02-18** 捕获的知名高级跨端监控框架 **`LightSpy` APT** 独立命令执行模块 **`ShellCommand.framework.zip`**（1.30 MB，`tags=['iOS','LightSpy','zip']`）：与本库同期捕获的 **`light.framework.zip`**（`27d982e7`，1.71 MB）及 Wave 32 逆向的 `SMSDelete.framework`、`WifiList.framework`、`PushMessage.framework` **完整拼合出 `LightSpy` 商业/国家级模块化间谍套件全景**——该插件专职在失陷苹果终端上提供交互式远程 Shell 执行与持久化控制。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `iOS/macOS-Framework` / `LightSpy-APT` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `ShellCommand.framework.zip` / `2025-02-18` / `1,297,070` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `iOS, LightSpy, zip` |
| 本地解包实体路径 | [59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59d1a108b96ac3f2/59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\59d1a108b96ac3f2\59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip`) |
| 本地加密归档包（密码 `infected`） | [59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip`) |
| 挂载主事件档案 | [[[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动]] |

## 2. 实际攻击手法与静态逆向实证

- **跨波次 5 大模块拼全 `LightSpy` 苹果监控体系**：从核心调度引擎（`light.framework`）、远程命令执行（`ShellCommand.framework`）到短信毁证（`SMSDelete.framework`）、Wi-Fi 定位（`WifiList.framework`）与推送监听（`PushMessage.framework`），全面验证高级苹果终端间谍软件的高度插件化工程演进。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`ios_macos_modular_apt_spyware_framework, remote_shell_command_execution_plugin`
  - 诱导/胁迫机制：`watering_hole_webkit_or_social_implant_stage2_plugin`
  - 规避与对抗特征：`modular_framework_plugin_architecture_1_30mb, on_demand_remote_shell_deployment_2025`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：建立 `LightSpy` 系列恶意 `.framework` 模块签名、目录结构与核心符号特征库，在文件落地或动态加载前阻断。
  - **HSDR（高敏行为识别）**：实时阻断非系统可信进程动态加载未公证外部 `.framework` 并派生交互式 Shell 与敏感隐私读取。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 主 Framework 与捆绑工具均为编译后 Mach-O，仅含 GNU 许可证等通用字符串，无 C2 或命令行为明文，SG 静态层无法成立。
- **落盘二进制精确校验**：`SHA-256 = 59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59d1a108b96ac3f2/59d1a108b96ac3f2e881f75b99fc2c32b811000287ebd10aa1c5ae070d2873fa.zip)

**实证复核摘要**：本地字节核验显示该归档为 30 成员的 iOS Framework，捆绑 bin/12、bin/13 两套 Unix 命令行工具，其中 ps 带 Apple 证书链与 iPhone Distribution 签名，结构上具备远程命令执行插件的特征。但主二进制与捆绑工具均无 C2 或命令明文，原报告所述 WebKit 水坑投递、交互式 Shell 与 LightSpy 家族归属无法由 ground_truth 证实。据此剔除 SG 静态层，仅保留 HSDR 与 3B-Agent，并把签名与投递链描述列为待重写项。

**本地磁盘实测证据锚点**：
- 解包实测 30 个成员，含 ShellCommand.framework 主二进制及 bin/12、bin/13 两套 Unix 工具（cat、touch、chgrp、uname、kill、ps、mkdir、mv、ls、cp、chown）。
- bin/13/ps 为 Mach-O（magic cffaedfe，85,648 字节），内嵌 Apple 证书链与『iPhone Distribution: jiu de (DQF6PC5T2P)』签名。
- bin/12/kill 为 93,952 字节 Mach-O（cffaedfe），仅含 hxxps://gnu[.]org/licenses/gpl[.]html、hxxps://translationproject[.]org/team/ 等通用 URL，并命中 get-task-allow 与 keychain-access-groups 键。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称『无代码签名 / 未公证镜像 / CodeSign ID N/A』，但实测 bin/13/ps 内嵌 Apple 证书链与『iPhone Distribution: jiu de (DQF6PC5T2P)』签名，签名状态描述与字节事实矛盾。
- 原 MD 的 watering_hole_webkit 投递链与 LightSpy 家族归属在 ground_truth 中无对应 URL 或字符串证据，仅能由目录名与来源池推断。
- 原 MD 称形态为 Script/Archive，实测主体为 Mach-O Framework；archive_sha256 cd6d… 无法在本地字节中复核（磁盘 zip 实测哈希即 59d1…）。
<!-- CLAUDE_AUDIT_END -->
