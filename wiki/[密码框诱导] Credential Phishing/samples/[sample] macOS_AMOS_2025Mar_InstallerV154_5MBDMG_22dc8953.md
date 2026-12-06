---
title: "[sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953（2025-03-22 AMOS 5.61MB逼真体量镜像Installer_v.1.54.dmg：模拟正规桌面安装包体积诱骗绕过拦截窃密）"
category: 密码框诱导
platform: macOS/DMG
family: AMOS
sha256: 22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c
archive_sha256: 70ff9a2ebae0bd830578e719bb5f4acad2eef311bd3fccedc0e462ae10aeb8d5
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\22dc8953d4ce40ab\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_installer_dmg
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - realistic_versioned_installer_v1_54_lure
evasion_techniques:
  - 5_61mb_medium_size_unsigned_amos_dmg
  - generic_versioned_installer_template
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_AMOS_2025Mar_InstallerV154_5MBDMG_22dc8953（2025-03-22 AMOS 5.61MB逼真体量镜像Installer_v.1.54.dmg：模拟正规桌面安装包体积诱骗绕过拦截窃密）

> **一句话画像**：**2025-03-22** 捕获的 5.61 MB 中等体量 `AmosStealer` 实样 **`Installer_v.1.54.dmg`**（无公证 DMG）：连同同期 `Launcher_v.7.38.dmg`（`a349425a`，1.16 MB）与 `RVS_v.5.75.dmg`（`65cfa8de`，455 KB）共同刻画 AMOS 商业后台自动生成带随机版本号后缀（`_v.X.YY.dmg`）磁盘映像的批量投毒模式。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `Installer_v.1.54.dmg` / `2025-03-22` / `5,611,360` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AMOSStealer, dmg` |
| 本地解包实体路径 | [22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/22dc8953d4ce40ab/22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\22dc8953d4ce40ab\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.dmg`) |
| 本地加密归档包（密码 `infected`） | [22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\22dc8953d4ce40ab457a687c8d8752519a508c84cf55863a4dc247e4fdd4444c.zip`) |
| 挂载主事件档案 | [[[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发]] |

## 2. 实际攻击手法与静态逆向实证

- **`<Word>_v.<N>.<NN>.dmg` 自动命名模板跨样本实证**：清晰揭示黑产批量分发平台自动拼接伪版本号绕过文件名哈希黑名单的规律。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_installer_dmg, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`realistic_versioned_installer_v1_54_lure`
  - 规避与对抗特征：`5_61mb_medium_size_unsigned_amos_dmg, generic_versioned_installer_template`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：结合“无 Apple 公证 + 泛化名带版本号 `Installer_v.*.dmg`”与内嵌 Ad-Hoc 载荷指纹拦截。
  - **HSDR（高敏行为识别）**：阻断挂载后发起的系统密码窗循环索密与钥匙串读取。
