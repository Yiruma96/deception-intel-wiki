---
title: "[sample] macOS_Poseidon_2026Jul_AccountsHelperFat_23f900e9（2026-07-14 Poseidon窃密器AccountsHelper实样：仿冒系统账户助手名+payload-55554944临时签名双架构Mach-O）"
category: 密码框诱导
platform: macOS/Mach-O
family: Poseidon
sha256: 23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1
archive_sha256: 868730a1433530d5abe452aa9afda56e84efcef914922e9d157c88f9ffac734d
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\23f900e9fb8ff57f\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - macos_credential_and_keychain_stealer
  - macos_accounts_helper_masquerade
coercion_mechanisms:
  - accounts_helper_system_process_name_spoof
evasion_techniques:
  - linker_signed_payload_55554944_adhoc
  - stripped_cpp_356kb_universal_fat
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] macOS_Poseidon_2026Jul_AccountsHelperFat_23f900e9（2026-07-14 Poseidon窃密器AccountsHelper实样：仿冒系统账户助手名+payload-55554944临时签名双架构Mach-O）

> **一句话画像**：**2026-07-14** 捕获的 `Poseidon` macOS 窃密器实样 `AccountsHelper`（356.5 KB，Universal Fat C++）：文件名刻意仿冒 macOS 原生账户守护组件命名风格（`AccountsHelper`），但内部代码签名 ID 暴露了编译源名 **`payload-5555494465e1644e81e73292a4bbe4f2dfd381f8`**（典型未签名/链接器临时签名恶意构建产物），专门用于配合伪造软件广告投递窃取浏览器与加密钱包凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `Poseidon` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `AccountsHelper` / `2026-07-14` / `356,496` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `Universal Fat` / `payload-5555494465e1644e81e73292a4bbe4f2dfd381f8` / `Ad-Hoc 临时签名` |
| 静态行为命中 | `stripped_or_encoded_binary` |
| 本地解包实体路径 | [23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/23f900e9fb8ff57f/23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\23f900e9fb8ff57f\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.macho`) |
| 本地加密归档包（密码 `infected`） | [23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\23f900e9fb8ff57f420901178a087cc5570dcaf1fd161d8e8c0b38fcdb4e68f1.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon macOS窃密木马借Google搜索广告冒充热门工具分发]] |

## 2. 实际攻击手法与静态逆向实证

- **文件名与内部 CodeSign ID 强烈矛盾**：外部交付文件名精心伪装为 `AccountsHelper`，而 Mach-O `LC_CODE_SIGNATURE` 槽位内嵌的原始构建标识直白暴露为 `payload-55554944...`，成为高价值静态取证铁证。
- **同谱系轻量 C++ 构建**：与 `AtomicStealer`（`c48bd4f6`）、`Odyssey`（`59c00aab`）共同证实 2025–2026 年主流 macOS 窃密器 MaaS 已全面转向“无开发者证书 + 链接器临时签名 + 极简 C++ 字符串隐藏 + ClickFix/右键打开绕过 Gatekeeper”的工业化模式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_accounts_helper_masquerade`
  - 诱导/胁迫机制：`accounts_helper_system_process_name_spoof`
  - 规避与对抗特征：`linker_signed_payload_55554944_adhoc, stripped_cpp_356kb_universal_fat`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：解析 Mach-O 代码签名槽位，对「文件名伪装系统 `AccountsHelper` 但内部签名 ID 含 `payload-55554944` 等黑产默认名」的样本直接判定高危。
  - **HSDR（高敏行为识别）**：实时阻断非 `/System/Library/` 路径运行的 `AccountsHelper` 访问 Keychain、浏览器数据库与钱包目录。
