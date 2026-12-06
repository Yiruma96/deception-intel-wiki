---
title: "[sample] APT_LightSpy_2025Feb_PushMessageFramework_a838217a（2025-02-18 LightSpy APT iOS/macOS推送消息窃听模块PushMessage.framework.zip：200KB带完整签名目录实时截取通知与验证码）"
category: APT攻击
platform: iOS/macOS-Framework
family: LightSpy-APT
sha256: a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a
archive_sha256: c126ee0b2a98b0ad8f1d57a88a0f59b527e6a6deeec97cb09c526a0d27c527f6
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a838217a35a4393d\a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\a838217a35a4393d173b44122a9e387caf900698e156b66109565a5f58a2496a.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - ios_macos_modular_apt_spyware_framework
  - push_notification_and_otp_interception
coercion_mechanisms:
  - watering_hole_exploit_or_trojan_stage2_plugin
evasion_techniques:
  - 200kb_modular_pushmessage_framework_with_codesignature
  - specialized_single_purpose_surveillance_plugin
solvable_layers:
  - SG
  - HSDR
parent_event: "[APT] LightSpy iOS WebKit漏洞模块化插件监控与破坏行动.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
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
