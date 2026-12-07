---
title: "[sample] APT_ModularSpyware_SMSDeleteFramework_Suite_03ce636f（模块化苹果生态监控套件SMSDelete.framework实样：配套WifiList与PushMessage独立签名Framework实施短信灭迹与无线情报窃取）"
category: APT攻击
platform: iOS
family: Modular-Apple-Spyware
sha256: 03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036
archive_sha256: 677079546f91dd86267f5d2c63819f49d9f568b3e9baf3bbe7aeb95d5471913f
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\03ce636fa5e4be6e\\03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["ios_modular_spyware_framework", "sms_evidence_destruction"]
coercion_mechanisms: ["post_compromise_implant_module"]
evasion_techniques: ["modular_framework_decomposition", "embedded_codesignature_packaging"]
solvable_layers: ["SG", "HSDR"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md"
analyzed_at: 2026-12-07
wave: overnight-wave-32
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_ModularSpyware_SMSDeleteFramework_Suite_03ce636f（模块化苹果生态监控套件SMSDelete.framework实样：配套WifiList与PushMessage独立签名Framework实施短信灭迹与无线情报窃取）

> **一句话画像**：本地 MalwareBazaar 样本库捕获的 **商业级/APT 模块化苹果生态间谍组件套件**代表实样 **`SMSDelete.framework`**（80.2 KB，带完整 `_CodeSignature` 目录结构），并与同批同时间戳结构封装的 **`WifiList.framework`**（`a933b89e`，95.6 KB）及 **`PushMessage.framework`**（`a838217a`，200.2 KB）组成标准插拔式监控模块矩阵——分别负责静默删除关键告警短信灭迹、采集周边 Wi-Fi 列表定位及拦截推送消息。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `macOS/iOS-Framework` / `Modular-Apple-Spyware` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘） |
| 归档内路径 / 形态 / 体积 | `03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip` / `Script/Doc` / `80,203` 字节 |
| 代码签名链 / CodeSign ID | `无代码签名` / `N/A` |
| 编译器与运行时 / 静态行为命中 | `binary_or_archive` / `packed_or_container_payload` |
| 本地解包实体路径 | [03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/03ce636fa5e4be6e/03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\03ce636fa5e4be6e\03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip`) |
| 挂载主事件档案 | [[[APT] FinSpy与GravityRAT商业及区域APT跨平台macOS监控与伪装聊天木马]] |

## 2. 实际攻击手法与静态逆向实证

- **三联模块同源架构实证**：三个独立 ZIP 归档采用完全一致的 `*.framework/` + `_CodeSignature/` 封装规范（`SMSDelete` / `WifiList` / `PushMessage`），典型体现商业监控/APT 平台按目标任务动态按需下发功能插件的工程设计。
- **毁证灭迹专项模块（`SMSDelete.framework`）**：专门用于清除运营商/银行安全告警短信以防止受害者察觉异常接管。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`apple_modular_spyware_framework, sms_evidence_destruction_and_wifi_recon`
  - 诱导/胁迫机制：`targeted_device_implant_post_compromise_module`
  - 规避与对抗特征：`modular_framework_decomposition_smsdelete_wifilist_pushmessage, embedded_codesignature_directory_packaging`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接识别并阻断未受信任签名的 `SMSDelete.framework` / `WifiList.framework` / `PushMessage.framework` 监控插件动态加载。
  - **HSDR（高敏行为识别）**：拦截非系统核心进程加载外部未公证 `.framework` 执行短信数据库篡改删除或批量采集周边 Wi-Fi 定位信息。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 包内为未加壳的 arm64 iOS 动态框架，含公开头文件 `SMSDelete.h` 与 Info.plist，包结构与元数据可在静态层解析；但本批取证未提供主二进制的行为字符串。
- **落盘二进制精确校验**：`SHA-256 = 03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/03ce636fa5e4be6e/03ce636fa5e4be6e952216ff89c5f6e76fc4616dbc78b772d2c4e4a91bdf4036.zip)

**实证复核摘要**：实样为 80,203 字节 zip 封装的单个 `SMSDelete.framework`（30 个成员），Info.plist 显示其为 iPhoneOS/arm64 的 iOS 动态框架，Bundle ID 为占位的 `com[.]example[.]SMSDelete`，并含 `_CodeSignature/CodeResources` 与 CocoaLumberjack 头文件。本批 ground_truth 仅覆盖元数据与成员清单层，未提供主可执行文件的行为字符串，因此“静默删除短信灭迹”及配套 WifiList/PushMessage 框架均只能视为名称推断而非字节证实。原 MD 将平台标为 macOS/iOS 且称无代码签名，与其自身列出的 `_CodeSignature` 目录及 Info.plist 事实相抵触，需重写。

**本地磁盘实测证据锚点**：
- 实测 80,203 字节 zip（magic `504b0304`），SHA-256 `03ce636f…df4036`，共 30 个成员（ground_truth 仅枚举前 15 项），全部位于 `SMSDelete.framework/` 下。
- Info.plist（`bplist00`）显示 CFBundleIdentifier `com[.]example[.]SMSDelete`、CFBundleExecutable `SMSDelete`、DTPlatformName `iphoneos`、架构 `arm64`，编译环境 Xcode 12.1 / iPhoneOS 14.3。
- 包内含 `SMSDelete.framework/_CodeSignature/CodeResources`、`Headers/SMSDelete.h` 与 CocoaLumberjack 头文件，表明为带签名目录的 ObjC 动态框架组件。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 平台标注为 `macOS/iOS-Framework`，但 Info.plist 实测 DTPlatformName=`iphoneos`、CFBundleSupportedPlatforms=`iPhoneOS`、UIDeviceFamily、arm64，实为 iOS 框架。
- 原 MD 表格称“无代码签名 / N/A”，与取证成员 `SMSDelete.framework/_CodeSignature/CodeResources` 矛盾，且与其一句话结论中的“带完整 _CodeSignature”自相矛盾。
- 原 MD 声称同批封装 `WifiList.framework`（a933b89e）与 `PushMessage.framework`（a838217a），本 zip 仅含 `SMSDelete.framework`，配套框架在 ground_truth 中无字节可验。
- 原 MD 将样本形态标为 `Script/Doc`，实测为 zip 容器（magic `504b0304`）；且 ground_truth 未给出 SMSDelete 主二进制行为字符串，“静默删除短信灭迹”仅由框架名推断。
<!-- CLAUDE_AUDIT_END -->
