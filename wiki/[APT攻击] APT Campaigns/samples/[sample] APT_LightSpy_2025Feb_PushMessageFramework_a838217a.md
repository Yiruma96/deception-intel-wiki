---
title: "[sample] APT_LightSpy_2025Feb_PushMessageFramework_a838217a（2025-02-18 LightSpy APT iOS/macOS推送消息窃听模块PushMessage.framework.zip：200KB带完整签名目录实时截取通知与验证码）"
category: APT攻击
platform: iOS
family: LightSpy-APT
sha256: a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a
archive_sha256: c126ee0b2a98b0ad8f1d57a88a0f59b527e6a6deeec97cb09c526a0d27c527f6
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a838217a35a4393d\\a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["ios_framework_bundle", "push_message_named_module"]
coercion_mechanisms: ["no_ui_coercion_observed"]
evasion_techniques: ["_CodeSignature_resource_dir_present", "open_source_component_blending"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: APT攻击
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_LightSpy_2025Feb_PushMessageFramework_a838217a（2025-02-18 LightSpy APT iOS/macOS推送消息窃听模块PushMessage.framework.zip：200KB带完整签名目录实时截取通知与验证码）

> **一句话画像**：**2025-02-18** 与 `ShellCommand.framework.zip`（`59d1a108`）同日捕获的 **`LightSpy` APT** 专项通知窃听插件 **`PushMessage.framework.zip`**（200.2 KB，带完整 `_CodeSignature/` 结构）：专职在失陷 iOS/macOS 设备上截取系统与第三方即时通讯/金融应用的推送消息（包含锁屏预览明文与二次认证提醒），补齐本库 `LightSpy` **核心调度 + 远控 Shell + 短信灭迹 + 推送窃听**四大实测落盘模块矩阵。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a` |
| 所属赛道 / 平台 / 家族 | `APT攻击` / `iOS/macOS-Framework` / `LightSpy-APT` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `PushMessage.framework.zip` / `2025-02-18` / `200,200` 字节 |
| 形态 / 签名链 / CodeSign ID | `Script/Archive` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `iOS, LightSpy, zip` |
| 本地解包实体路径 | [a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a838217a35a4393d/a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a838217a35a4393d\a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip`) |
| 本地加密归档包（密码 `infected`） | [a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip`) |
| 挂载主事件档案 | [[[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动]] |

## 2. 实际攻击手法与静态逆向实证

- **精准截取锁屏推送绕过应用内加密**：无需破解加密聊天客户端本地数据库，直接劫持推送消息通道即可捕获即时通讯通知与金融验证码，与 Android 侧 `NotificationListenerService` 窃密形成跨生态精确镜像。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`ios_macos_modular_apt_spyware_framework, push_notification_and_otp_interception`
  - 诱导/胁迫机制：`watering_hole_exploit_or_trojan_stage2_plugin`
  - 规避与对抗特征：`200kb_modular_pushmessage_framework_with_codesignature, specialized_single_purpose_surveillance_plugin`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接拦截 `LightSpy` `PushMessage.framework` 目录指纹与二进制特征。
  - **HSDR（高敏行为识别）**：阻断非系统推送守护进程加载外部未公证 `.framework` 钩取通知中心数据。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 主二进制 PushMessage.framework/PushMessage 未被 ground_truth 提取或字节级解析，缺乏行为字符串、API 导入与 C2 线索，无法支撑 SG 静态判定，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a838217a35a4393d/a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip)

**实证复核摘要**：本地实证仅能确认这是一个 200,200 字节、含 31 个成员的 iOS 框架 zip：Bundle ID 为 com.PushMessage，Info.plist 标注 iPhoneOS 平台与 MinimumOSVersion 11.0，捆绑 CocoaAsyncSocket 文档与 CocoaLumberjack 开源头文件，并带 _CodeSignature/CodeResources 资源清单。主可执行文件 PushMessage.framework/PushMessage 的字节未被 ground_truth 提取解析，静态层面无法证实推送通知截取、验证码窃取或 C2 通信等任何行为；将其归属 LightSpy APT 只能依赖报告外部的 MalwareBazaar 元数据，本审计无法字节级验证。原报告的行为叙述与签名口径明显超出实证边界，须按实测证据重写。

**本地磁盘实测证据锚点**：
- 实样为 200,200 字节 zip（magic 504b0304），SHA-256 a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a，解包共 31 个成员，含 PushMessage.framework/PushMessage、Info.plist、_CodeSignature/CodeResources、Headers/PushMessage.h 及 15 个 CocoaLumberjack 头文件等。
- Info.plist（bplist，747 字节）实测：CFBundleIdentifier=com[.]PushMessage、CFBundlePackageType=FMWK、MinimumOSVersion=11[.]0、CFBundleSupportedPlatforms=iPhoneOS、UIDeviceFamily=1（arm64），指向 iOS 框架而非 macOS。
- Documentation.html（1,865 字节）正文为 CocoaAsyncSocket 开源项目说明，仅含 hxxps://github[.]com/robbiehanson/CocoaAsyncSocket、hxxp://groups[.]google[.]com/group/cocoaasyncsocket 等文档链接，未见 C2 或恶意 URL。

**自查纠偏记录（较旧版报告修正项）**：
- MD 表格称“无代码签名 / 未公证镜像”，标题与正文却称“带完整签名目录”，而实体仅见 `_CodeSignature/CodeResources` 资源清单，ground_truth 无 CMS/CodeDirectory 或签名主体信息，两种口径均无法证实且自相矛盾。
- MD 将平台写为“iOS/macOS-Framework”，但 Info.plist 实测为 `CFBundleSupportedPlatforms=iPhoneOS`、`DTPlatformName=iphoneos`、`DTSDKName=iphoneos14.3`、`MinimumOSVersion=11.0`，无任何 macOS 平台证据。
- MD 宣称“实时截取推送消息 / 锁屏预览明文 / 二次验证码”，但 ground_truth 对主可执行文件 PushMessage.framework/PushMessage 无任何字节分析、字符串或 API 证据，全部行为叙述超出实证边界。
- MD 将 `Documentation.html` 与 `include/` 头文件视为专用窃听实现；实测 Documentation.html 仅为 CocoaAsyncSocket 开源库文档，include 下为 CocoaLumberjack 开源头文件，属常见第三方依赖，不构成恶意功能证据。
- MD 给出的 archive_sha256 `c126ee0b...527f6`、“2025-02-18 捕获”及“MalwareBazaar 标签 iOS/LightSpy/zip”均不在 ground_truth 中，无法核验；实样 SHA-256 仅与 zip 本体一致。
<!-- CLAUDE_AUDIT_END -->
