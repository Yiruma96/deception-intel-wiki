---
title: "[sample] WinBAT_DCRat_2026Nov_EDRMarker_BatchPSPolyglot_ff34caae（2026-11-20 DCRat 2.53MB批处理多态体edr_marker(1).bat：复现<# : @echo off自复制update.ps1双语骨架窃密）"
category: 密码框诱导
platform: Windows
family: DCRat-Polyglot
sha256: ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1
archive_sha256: 64a35555180a96d9d348b3e52f316fb0a04c07b78b47a1744c48a08f55be770f
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ff34caae4b69226b\\ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["batch_powershell_polyglot_launcher", "staged_powershell_payload_execution", "user_temp_self_copy"]
coercion_mechanisms: ["system_update_title_camouflage"]
evasion_techniques: ["cmd_variable_character_splitting", "hidden_window_powershell_execution_policy_bypass", "double_base64_encoded_stage"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 外层 BAT/PowerShell 骨架为明文可读，自复制路径、隐藏窗口启动参数与双层 Base64 解码链均可从字节中静态提取，SG 静态层成立。
- **落盘二进制精确校验**：`SHA-256 = ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ff34caae4b69226b/ff34caae4b69226b395084458f22e41eeebd3424e1211aedfe03e4ed6e6597b1.bat)

**实证复核摘要**：ground_truth 证实该 2,525,895 字节样本为明文可读的 BAT/PowerShell 多语体投递器：头部以 `<# : @echo off` 伪装并自复制为 `C:\Temp\update.ps1`，再经变量拆字拼出隐藏窗口、-ExecutionPolicy Bypass 的 PowerShell 执行链；尾部为双层 Base64 还原后 ScriptBlock 动态执行的内层载荷。样本 has_pwd_input 为 false 且 urls 为空，无任何密码框、网页登录框或覆盖层，原报告归入「密码框诱导」属子赛道误置，应改列静默窃密投递器。内层载荷未在 ground_truth 中解密，DCRat 家族归属及与 AsyncRAT 样本共享生成器的说法缺乏字节级佐证，静态结论须严格限定在外层投递行为边界。

**本地磁盘实测证据锚点**：
- magic 3c23203a0d0a4065 与 text_head 开头 `<# : @echo off` 证实其为 BAT/PowerShell 注释多语体；头部执行 `title System Update`、`mkdir C:\Temp` 并将 `%~f0` 自复制为 `C:\Temp\update.ps1`。
- text_head 通过 sEt 随机变量拆字拼接出 `cmd.exe /c =PowerShell -NoP -WIn hIddeN -ep BypaSs -Command "& 'C:\Temp\update.ps1'"`，以隐藏窗口、执行策略绕过方式启动 PowerShell。
- text_tail 为两层 `[Convert]::FromBase64String` 经 UTF-8 还原后交由 `[ScriptBlock]::Create(...).Invoke()` 执行，内层约 2.5MB 载荷在 ground_truth 中未解密。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言家族为 DCRat 并与 dba0606b（AsyncRAT）共享逐字一致生成器骨架，但 ground_truth 中不存在任何家族特征字符串或对照字节，该归属无法字节级验证。
- 原 MD 的原始文件名 edr_marker(1).bat、首次捕获日期 2026-11-20 与 archive_sha256 未出现在 ground_truth 中，属不可核验元数据。
- 原 MD 称静态特征命中 frombase64string、iex，ground_truth 尾部实测为 [ScriptBlock]::Create(...) + .Invoke()，未见 iex 字面量，特征描述与实测不符。
- 原 MD 归入「密码框诱导」，但 ground_truth 显示 has_pwd_input 为 false 且 urls 为空，无假密码弹窗、网页登录框或银行覆盖层证据，属子赛道误置。
<!-- CLAUDE_AUDIT_END -->
