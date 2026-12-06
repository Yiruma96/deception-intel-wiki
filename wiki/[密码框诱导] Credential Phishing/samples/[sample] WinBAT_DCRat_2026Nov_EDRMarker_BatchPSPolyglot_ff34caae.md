---
title: "[sample] WinBAT_DCRat_2026Nov_EDRMarker_BatchPSPolyglot_ff34caae（2026-11-20 DCRat 2.53MB批处理多态体edr_marker(1).bat：复现<# : @echo off自复制update.ps1双语骨架窃密）"
category: 密码框诱导
platform: Windows/BAT
family: DCRat-Polyglot
sha256: ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1
archive_sha256: 64a35555180a96d9d348b3e52f316fb0a04c07b78b47a1744c48a08f55be770f
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ff34caae4b69226b\ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - windows_batch_powershell_polyglot
  - credential_and_keystroke_harvester
coercion_mechanisms:
  - system_update_console_title_camouflage
evasion_techniques:
  - cross_family_batch_ps_polyglot_builder_reuse
  - 2_53mb_single_char_set_obfuscation
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
---

# [sample] WinBAT_DCRat_2026Nov_EDRMarker_BatchPSPolyglot_ff34caae（2026-11-20 DCRat 2.53MB批处理多态体edr_marker(1).bat：复现<# : @echo off自复制update.ps1双语骨架窃密）

> **一句话画像**：**2026-11-20** 捕获的 **2.53 MB `DCRat` Batch/PowerShell 多态体实样 `edr_marker(1).bat`**：与 9 天后捕获的 `AsyncRAT` `9848945839Refunds.bat`（`dba0606b`，2.56 MB）竟共享**逐字一致的 `<# : @echo off / title System Update / Copy /y "%~f0" "C:\Temp\update.ps1" / sEt FWFBZHXFNXZYKWRDHQCANE=e&&` 商业化加壳生成器骨架**，证实同一地下多态加壳服务同时向 `DCRat` 与 `AsyncRAT` 客户供货。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Windows/BAT` / `DCRat-Polyglot` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `edr_marker(1).bat` / `2026-11-20` / `2,525,895` 字节 |
| 文件形态 / 静态特征命中 | `bat` / `frombase64string, iex` |
| 本地解包实体路径 | [ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ff34caae4b69226b/ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ff34caae4b69226b\ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat`) |
| 本地加密归档包（密码 `infected`） | [ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.zip`) |
| 挂载主事件档案 | [[[事件] Vidar Stealer 330MB膨胀ISO、TikTok盗版视频与Telegram死信箱C2]] |

## 2. 实际攻击手法与静态逆向实证

- **跨家族共享同一商业 Crypter（加壳器）的逐字节铁证**：两条不同木马家族（`DCRat` vs `AsyncRAT`）共享完全相同的随机变量名 `FWFBZHXFNXZYKWRDHQCANE` 与 `C:\Temp\update.ps1` 落盘路径，极大放大端侧 `SG` 单条加壳器特征的跨家族覆盖杠杆。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`windows_batch_powershell_polyglot, credential_and_keystroke_harvester`
  - 诱导/胁迫机制：`system_update_console_title_camouflage`
  - 规避与对抗特征：`cross_family_batch_ps_polyglot_builder_reuse, 2_53mb_single_char_set_obfuscation`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接针对该商业多态加壳器骨架（`<# : @echo off` + `%~f0` 自复制到 `C:\Temp\update.ps1` + 2.5 MB 单字母 `set`）一条规则同时拦截 `DCRat`/`AsyncRAT` 等多家族载荷。
  - **HSDR（高敏行为识别）**：拦截批处理自复制 `.ps1` 并启动内存加载窃密。
