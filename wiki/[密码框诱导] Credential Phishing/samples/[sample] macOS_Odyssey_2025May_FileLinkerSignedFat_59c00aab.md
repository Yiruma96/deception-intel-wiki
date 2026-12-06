---
title: "[sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab（2025-05-12 Odyssey窃密器File实样：169KB极简C++双架构Mach-O与File-55554944临时签名）"
category: 密码框诱导
platform: macOS/Mach-O
family: Odyssey
sha256: 59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad
archive_sha256: e9a0159673452d279cd1ebf5e949e7a3227746e414a0b5992e1bd6539706cd3b
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\59c00aab2126eed4\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - macos_credential_and_keychain_stealer
  - macos_gatekeeper_social_bypass
coercion_mechanisms:
  - generic_file_executable_lure
evasion_techniques:
  - minimal_169kb_stripped_cpp_universal_fat
  - linker_signed_file_55554944_adhoc
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] macOS_Odyssey_2025May_FileLinkerSignedFat_59c00aab（2025-05-12 Odyssey窃密器File实样：169KB极简C++双架构Mach-O与File-55554944临时签名）

> **一句话画像**：**2025-05-12** 在野落盘的 `Odyssey` macOS 窃密器实样 `File`（仅 168.9 KB，Universal Fat C++）：作为同族 MaaS 三巨头（`AMOS`/`Poseidon`/`Odyssey`）中体积最精悍的变体之一，采用无开发者证书的 `File-555549440243acaf445a3a6b86562a46fdcb1a4a` 临时签名并全量隐藏静态明文载荷，通常经假文档镜像或终端复制命令绕过 Gatekeeper 执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `macOS/Mach-O` / `Odyssey` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `File` / `2025-05-12` / `168,880` 字节 |
| 二进制架构 / 代码签名 ID / 签名状态 | `Universal Fat` / `File-555549440243acaf445a3a6b86562a46fdcb1a4a` / `Ad-Hoc 临时签名` |
| 静态行为命中 | `stripped_or_encoded_binary` |
| 本地解包实体路径 | [59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59c00aab2126eed4/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\59c00aab2126eed4\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.macho`) |
| 本地加密归档包（密码 `infected`） | [59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\59c00aab2126eed4d1e4a94b6772c806f4088913f5afee62829e0683c33fd3ad.zip`) |
| 挂载主事件档案 | [[[事件] Poseidon与Odyssey与Banshee盗用XProtect加密算法及Apple公证签名macOS窃密]] |

## 2. 实际攻击手法与静态逆向实证

- **169 KB 极致瘦身双架构载荷**：同时打包 `x86_64` 与 `arm64` 两个完整切片却仅 168.9 KB，静态节区完全剥离明文 C2 域名与弹窗文案，证明纯静态字符串扫描面对 2025–2026 新一代 macOS 窃密器存在显著检出盲区。
- **与 Poseidon / AtomicStealer 形成纵向演进对照**：三者横跨 `2025-05`、`2026-07`、`2026-08` 三个时间节点，持续复现相同的 C++ Universal Fat + `-55554944` 临时签名范式。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`macos_credential_and_keychain_stealer, macos_gatekeeper_social_bypass`
  - 诱导/胁迫机制：`generic_file_executable_lure`
  - 规避与对抗特征：`minimal_169kb_stripped_cpp_universal_fat, linker_signed_file_55554944_adhoc`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在非开发机终端对来源于下载/挂载镜像的无公证 `-55554944` 临时签名 Universal Fat 可执行文件发出高危拦截。
  - **HSDR（高敏行为识别）**：在运行期捕获其调用系统密码框或批量外传用户凭据文件，形成对静态混淆的有效闭环。
