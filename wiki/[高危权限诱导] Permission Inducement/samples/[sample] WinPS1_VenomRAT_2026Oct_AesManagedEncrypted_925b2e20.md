---
title: "[sample] WinPS1_VenomRAT_2026Oct_AesManagedEncrypted_925b2e20（2026-10-09 VenomRAT极简2.5KB AES加密内存加载器encrypted.ps1：AesManaged动态解密规避静态查杀执行HVNC远控）"
category: 高危权限诱导
platform: Windows/PS1
family: VenomRAT
sha256: 925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455
archive_sha256: 1e9c31fafaeabd2bf56d576820f1387696386fff5034020403e2b984648bf0a5
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\925b2e20881a21e7\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_powershell_aes_memory_loader
  - windows_hvnc_remote_takeover
coercion_mechanisms:
  - freight_svg_or_clickfix_stage2_ps1_payload
evasion_techniques:
  - 2_5kb_aesmanaged_base64_in_memory_decryption
  - randomized_powershell_variable_names
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WinPS1_VenomRAT_2026Oct_AesManagedEncrypted_925b2e20（2026-10-09 VenomRAT极简2.5KB AES加密内存加载器encrypted.ps1：AesManaged动态解密规避静态查杀执行HVNC远控）

> **一句话画像**：**2026-10-09** 捕获的 **`VenomRAT`** 精简 2.53 KB 加密加载器实样 **`encrypted.ps1`**（标签 `boxter`、`VenomRAT`）：使用随机化变量名将 AES 密钥与密文以 Base64 内联存储，通过 .NET `System.Security.Cryptography.AesManaged` 在内存解密并直接执行 `Invoke-Expression` 拉起 `VenomRAT` 隐蔽 HVNC 桌面接管载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Windows/PS1` / `VenomRAT` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `encrypted.ps1` / `2026-10-09` / `2,527` 字节 |
| 文件形态 / 静态特征命中 | `ps1` / `frombase64string, invoke-expression, iex` |
| 本地解包实体路径 | [925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.ps1](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/925b2e20881a21e7/925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\925b2e20881a21e7\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.ps1`) |
| 本地加密归档包（密码 `infected`） | [925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip`) |
| 挂载主事件档案 | [[[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持]] |

## 2. 实际攻击手法与静态逆向实证

- **极简 2.5 KB AES 加密壳对抗静态明文特征**：与同波 4.49 MB `DCRat` 形成近 1,800 倍体积反差，实证脚本类木马同时向“超轻量纯加密壳”与“超重型 OOP 膨胀体”两端分化。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_powershell_aes_memory_loader, windows_hvnc_remote_takeover`
  - 诱导/胁迫机制：`freight_svg_or_clickfix_stage2_ps1_payload`
  - 规避与对抗特征：`2_5kb_aesmanaged_base64_in_memory_decryption, randomized_powershell_variable_names`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中 2–10 KB PowerShell 中「随机变量名 + `FromBase64String` 密钥/密文 + `AesManaged` + `Invoke-Expression`」高危解密执行骨架。
  - **HSDR（高敏行为识别）**：借助 AMSI 在 `AesManaged` 解密后的明文执行瞬间拦截 `VenomRAT` HVNC 模块。
