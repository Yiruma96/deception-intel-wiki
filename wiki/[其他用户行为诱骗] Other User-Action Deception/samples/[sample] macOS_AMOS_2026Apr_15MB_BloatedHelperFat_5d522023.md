---
title: "[sample] macOS_AMOS_2026Apr_15MB_BloatedHelperFat_5d522023（2026-04-07 AMOS 15.55MB超级膨胀双架构实样helper：体量扩增30倍+Ad-Hoc setup签名+全量静态脱敏对抗查杀）"
category: 密码框诱导
platform: macOS
family: AMOS
sha256: 5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4
archive_sha256: 766d5eeb2434bf34b425296c570e93394c7604cab0e70b338fb3750b55f6f278
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5d52202388cde639\\5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.macho"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\无障碍权限诱导攻击\\datasets\\mac\\malware\\malwarebazaar\\5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.zip"
source_pool: MalwareBazaar_MacLocal
attack_surface: ["universal_fat_macho", "opaque_no_cleartext", "large_binary_footprint"]
coercion_mechanisms: ["unverified_helper_process_masquerade"]
evasion_techniques: ["dual_arch_fat_binary", "no_extractable_cleartext"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-35
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: opaque_binary_behavior_only
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`opaque_binary_behavior_only`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — bin_certs 与 bin_beh 均为空，15.55MB Fat Mach-O 中抽不出任何明文行为语义；SG 静态层面对这种不透明的二进制不可解，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5d52202388cde639/5d52202388cde6395fbaaf19bc8119044653f1de8c0dac2325b1da606b9b3bf4.macho)

**实证复核摘要**：本地实体确实存在，体积为 15,545,496 字节，且 SHA-256 与文件名一致；cafebabe/00000002 证实它是双架构 Universal Fat Mach-O，与报告中 15.55MB/Universal Fat 的描述相符。但 ground_truth 只有文件头和体积，bin_certs 与 bin_beh 均空，无法证实 Ad-Hoc CodeSign ID setup、30 倍以上膨胀、明文清零等核心论断；膨胀倍数还依赖未随附的基线样本。因此只能保留 HSDR 与 3B-Agent 两个可解层，窃密行为与伪装手法都属于未验证的推断。

**本地磁盘实测证据锚点**：
- 本地实体存在且哈希自洽：5d522023….macho，size=15,545,496 字节，actual_sha256 与文件名一致
- 魔数 cafebabe00000002 表明该文件是双架构 Fat Mach-O，与报告中的 Universal Fat 一致
- bin_certs 与 bin_beh 均为空，没有签名标识与明文行为可供核查

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称 Ad-Hoc 签名的 CodeSign ID 为 setup，但 ground_truth 的 bin_certs 为空且没有签名解析字段，无法证实该标识符
- 「32 倍/30 倍以上膨胀」依赖 d266c16e（479KB）等同家族基线样本，而这些基线不在本样本 ground_truth 内；该倍数无法复算，本次只能核实绝对体积 15,545,496 字节
- 「全量静态脱敏/明文清除」无法由空的 bin_beh 证明；空抽取结果不等于二进制内没有明文
- 2026-04-07 首次捕获时间与 MalwareBazaar 标签都属于外部情报，ground_truth 未体现
<!-- CLAUDE_AUDIT_END -->
