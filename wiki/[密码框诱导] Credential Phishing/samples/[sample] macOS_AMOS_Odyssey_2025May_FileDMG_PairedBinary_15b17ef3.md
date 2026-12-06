---
title: "[sample] macOS_AMOS_Odyssey_2025May_FileDMG_PairedBinary_15b17ef3（2025-05-12 AMOS/Odyssey同日配对File.dmg实样：402KB外层DMG与Wave 30同日169KB Odyssey File内核形成镜像-载荷完整配对）"
category: 密码框诱导
platform: macOS/DMG
family: Odyssey-AMOS
sha256: 15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7
archive_sha256: 14ff22a41023172bfe52ec479b6f0f53dc58bcdfedc021fbeb0c2a597a0632a1
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15b17ef342a4f873\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg"
local_archive_path: "c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface:
  - macos_fake_file_dmg_container
  - macos_credential_and_keychain_stealer
coercion_mechanisms:
  - generic_file_dmg_document_disguise_lure
evasion_techniques:
  - 402kb_unsigned_file_dmg_wrapping_169kb_fat_binary
  - same_day_may2025_odyssey_campaign_pair
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
---

# [sample] macOS_AMOS_Odyssey_2025May_FileDMG_PairedBinary_15b17ef3（2025-05-12 AMOS/Odyssey同日配对File.dmg实样：402KB外层DMG与Wave 30同日169KB Odyssey File内核形成镜像-载荷完整配对）

> **一句话画像**：**2025-05-12** 捕获的 **`AmosStealer / Odyssey`** 外层容器实样 **`File.dmg`**（402.2 KB 无公证 DMG）：与本库 Wave 30 在**完全同一天（`2025-05-12`）**捕获并逆向的 169 KB `Odyssey` 双架构 C++ Mach-O 实样 `File`（`59c00aab`，`id=File-555549440243acaf4...`）精准形成**“外层 402 KB `File.dmg` 镜像 <-> 内层 169 KB `File` 剥离双架构载荷”的一对一完整配对实证**。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/DMG` / `Odyssey-AMOS` |
| 样本来源池 | `MalwareBazaar_MacLocal`（实样已永久解包落盘，已交叉核验 MalwareBazaar 原始情报） |
| 原始交付文件名 / 首次捕获 / 体积 | `File.dmg` / `2025-05-12` / `402,210` 字节 |
| 形态 / 签名链 / CodeSign ID | `DMG` / `无代码签名 / 未公证镜像` / `N/A` |
| MalwareBazaar 情报标签 | `AmosStealer, dmg, Odyssey` |
| 本地解包实体路径 | [15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15b17ef342a4f873/15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15b17ef342a4f873\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.dmg`) |
| 本地加密归档包（密码 `infected`） | [15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/malwarebazaar/15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip) (`c:\my_huawei\端安全检测智能体\无障碍权限诱导攻击\datasets\mac\malware\malwarebazaar\15b17ef342a4f87309e096286e35409f3d1d19a745b0979b64e8a1c0d8e803d7.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **同日外层 DMG 与内层 Mach-O 完美配对**：清晰量化了从下载挂载（`SG` 拦截 402 KB 无公证 `File.dmg`）到执行窃密（`HSDR` 拦截 169 KB 无明文 `File` 二进制）的双层纵深防御衔接。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_fake_file_dmg_container, macos_credential_and_keychain_stealer`
  - 诱导/胁迫机制：`generic_file_dmg_document_disguise_lure`
  - 规避与对抗特征：`402kb_unsigned_file_dmg_wrapping_169kb_fat_binary, same_day_may2025_odyssey_campaign_pair`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：阻断无公证且以泛化文档名 `File.dmg` 交付的 402 KB 镜像，同时识别内层 `File-55554944*` 临时签名。
  - **HSDR（高敏行为识别）**：在运行期捕获其弹出密码框与窃取钥匙串/浏览器凭据。
