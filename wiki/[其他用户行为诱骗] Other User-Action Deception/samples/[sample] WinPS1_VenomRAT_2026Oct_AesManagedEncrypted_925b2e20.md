---
title: "[sample] WinPS1_VenomRAT_2026Oct_AesManagedEncrypted_925b2e20（2026-10-09 VenomRAT极简2.5KB AES加密内存加载器encrypted.ps1：AesManaged动态解密规避静态查杀执行HVNC远控）"
category: 高危权限诱导
platform: Windows
family: VenomRAT
sha256: 925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455
archive_sha256: 1e9c31fafaeabd2bf56d576820f1387696386fff5034020403e2b984648bf0a5
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\925b2e20881a21e7\\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["windows_powershell_aes_memory_loader", "in_memory_payload_decryption"]
coercion_mechanisms: ["no_user_interaction_silent_execution"]
evasion_techniques: ["aesmanaged_base64_payload", "deflate_compression_layering", "randomized_variable_identifiers"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 脚本全文为明文可读 PowerShell，Base64→AesManaged→DeflateStream→Invoke-Expression 的恶意骨架可在本地字节层直接确认，SG 可覆盖加载器本体；但内嵌密文载荷静态不可解，SG 无法验证其家族归属与最终行为。
- **落盘二进制精确校验**：`SHA-256 = 925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/925b2e20881a21e7/925b2e20881a21e797c69ec3bd8a1104fb3618bbfc4bd6c5d66148695bf82455.ps1)

**实证复核摘要**：该样本为 2,527 字节明文 PowerShell 脚本，本地实测字节显示其内嵌两段 Base64 数据：一段疑为 AES 密钥/IV，另一段为约 2KB 级密文，脚本通过 `AesManaged` 解密、`DeflateStream` 解压后以 `Invoke-Expression` 直接内存执行，属典型加密 stager 结构。但解密后的载荷静态完全不可见，ground_truth 中不存在任何 RAT 家族标识、C2 地址或 HVNC 相关字符串，原报告『VenomRAT / HVNC / 货运 SVG 附件』的结论均超出本地字节可证范围。样本亦无任何权限诱导弹窗或密码框 UI 元素，实为静默后台加载器，与『高危权限诱导』目录分类不符，应改归加密加载器/远程控制载荷投递子赛道。

**本地磁盘实测证据锚点**：
- 本地实样 2,527 字节 `.ps1`，SHA-256 实测值与 ground_truth 完全一致（925b2e20…f82455）；首行即 `$qmpdftme = [System[.]Convert]::FromBase64String("py/xXlCZXFlMhOzw+28WIQ7+udzX86xDE7f9FvSNj0I=")`，变量名系随机化生成。
- 全文可见 `New-Object "System[.]Security[.]Cryptography[.]AesManaged"` 与第二段 Base64 密文 `$gepzqst`；尾部调用 `TransformFinalBlock` 后经 `DeflateStream` 解压、`Encoding.UTF8.GetString` 转字符串，最终 `Invoke-Expression($wcxk)` 于内存执行。
- `urls` 字段为空、`has_pwd_input` 为 false：本地字节中既无 C2 地址，也无假密码输入框、网页登录框或任何权限诱导 UI 元素。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告断言家族为 VenomRAT、行为为 HVNC 远程桌面接管，但 ground_truth 全文不含任何家族标识、HVNC 关键字或 C2 地址，'urls' 字段为空，该结论属对解密载荷的脑补，本地字节无法验证。
- 原报告称其源自『货运 SVG 附件 / ClickFix stage2』投递链，但 ground_truth 中既无 URL、无邮件/附件元数据，也无任何投递语境字段，该出处不可证。
- ground_truth 的 magic 字段 24716d706466746d 实为脚本首 8 字节 "$qmpdftm" 的十六进制，并非有效文件格式魔数，原报告未提示该字段的局限性。
- 样本被归入『高危权限诱导』目录，但 ground_truth 显示 has_pwd_input 为 false，且脚本无任何权限诱导弹窗、设置引导或用户交互 UI，纯属后台加载器，目录归类与实测不符。
<!-- CLAUDE_AUDIT_END -->
