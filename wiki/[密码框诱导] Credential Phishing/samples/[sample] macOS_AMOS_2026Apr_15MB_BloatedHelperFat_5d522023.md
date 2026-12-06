---
title: "[sample] macOS_AMOS_2026Apr_15MB_BloatedHelperFat_5d522023（2026-04-07 AMOS 15.55MB超级膨胀双架构实样helper：体量扩增30倍+Ad-Hoc setup签名+全量静态脱敏对抗查杀）"
category: 密码框诱导
platform: macOS/Mach-O
family: AMOS
sha256: 5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4
archive_sha256: 766d5eeb2434bf34b425296c570e93394c7604cab0e70b338fb3750b55f6f278
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5d52202388cde639\5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.macho"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_credential_and_keychain_stealer
  - macos_bloated_universal_fat_binary
coercion_mechanisms:
  - generic_helper_setup_process_masquerade
evasion_techniques:
  - 15_55mb_30x_bloated_cpp_universal_fat
  - adhoc_codesign_setup_zero_cleartext_apr2026
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_AMOS_2026Apr_15MB_BloatedHelperFat_5d522023（2026-04-07 AMOS 15.55MB超级膨胀双架构实样helper：体量扩增30倍+Ad-Hoc setup签名+全量静态脱敏对抗查杀）

> **一句话画像**：**2026-04-07** 捕获的 **15.55 MB 超大膨胀型 `AmosStealer` Universal Fat C++ 实样 `helper`**（`adhoc=True`、`id=setup`）：与本库同家族标准变体（479 KB `d266c16e` -> 3.28 MB `e52dd701` -> 5.10 MB `48ef6835`）纵向比对，体量已被动态膨胀 **32 倍以上至 15.55 MB**，且二进制内彻底清除全部明文弹窗与 C2 字符串，专门规避基于轻体积和静态关键词的检测策略。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `helper` / `2026-04-07` / `15,545,496` 字节 |
| 形态 / 签名链 / CodeSign ID | `Universal Fat` / `Ad-Hoc 临时签名` / `setup` |
| MalwareBazaar 情报标签 | `amos, AmosStealer, macho, macos` |
| 本地解包实体路径 | [5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.macho](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d52202388cde639/5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.macho) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5d52202388cde639\5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.macho`) |
| 本地加密归档包（密码 `infected`） | [5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **AMOS 2025–2026 四档体积演进全谱（479 KB -> 3.28 MB -> 5.10 MB -> 15.55 MB）**：实证同一家族在 7 个月内将双架构 C++ 载荷膨胀超过 30 倍并保持静态零明文，强力论证仅靠静态特征库必然滞后，必须与 `HSDR` 运行期高敏行为监控深度融合。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_bloated_universal_fat_binary`
  - 诱导/胁迫机制：`generic_helper_setup_process_masquerade`
  - 规避与对抗特征：`15_55mb_30x_bloated_cpp_universal_fat, adhoc_codesign_setup_zero_cleartext_apr2026`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：识别外部下载无 Apple 公证、Ad-Hoc `id=setup` 却异常膨胀至 15 MB+ 且高熵脱敏的 `helper` 双架构 Mach-O。
  - **HSDR（高敏行为识别）**：在运行期捕获其弹出系统密码框、`dscl` 验密与批量打包浏览器/钥匙串/钱包数据，免疫任意倍数体积膨胀。
