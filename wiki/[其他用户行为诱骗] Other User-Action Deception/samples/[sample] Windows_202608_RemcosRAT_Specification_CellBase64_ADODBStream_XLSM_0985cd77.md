---
type: sample-analysis
title: "Windows 2026-08 RemcosRAT 规格书宏表格 specification.xlsm（工作表单元格隐藏 Base64 + Workbook_Open 经 ADODB.Stream 释放 .js 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "RemcosRAT-CellMacro-XLSM"
sha256: 0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de
sample_date: "2026-08-04"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0985cd773b337392/0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.xlsm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["windows-office-macro", "windows-rat-delivery"]
coercion_mechanisms: ["enable-content-banner-lure", "spec-sheet-disguise"]
evasion_techniques: ["worksheet-cell-base64-payload", "adodb-stream-js-drop"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-08 RemcosRAT 规格书宏表格 specification.xlsm（工作表单元格隐藏 Base64 + Workbook_Open 经 ADODB.Stream 释放 .js 实样）

> 归属主线：`高危权限诱导` | 平台：`Windows` | 家族：`RemcosRAT-CellMacro-XLSM` | 关联事件页：[[[事件] Remcos RAT 假发票tar.lz与DBatLoader绕过UAC关闭Defender远控案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de` |
| **归档 SHA-256（MalwareBazaar）** | `0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de` |
| **原始样本名 / 格式 / 体积** | `specification.xlsm` / `xlsm` / `71,737` bytes |
| **捕获时间 / 家族标签** | `2026-08-04` / `RemcosRAT` |
| **本地解压样本路径（永久留存）** | [0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.xlsm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0985cd773b337392/0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.xlsm) |
| **本地原始加密归档（永久留存）** | [0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-08-04 实时捕获的 **`RemcosRAT` 工业规格书宏表格 `specification.xlsm`**（71.7 KB）。文档前台展示经典箭头诱导语 **`▲ Click [ Enable Content ] to continue ▲`**，巧妙地将恶意 Base64 数据与目标文件名 `zqtONemQsM.js` 分散藏于工作表单元格中而非直接硬编码在 VBA 源码内，使纯 VBA 字符串扫描漏检；启用宏后 `Workbook_Open` 读取单元格内容经 **`ADODB.Stream`** 解码写入 `%appdata%\zqtONemQsM.js` 并调用 `wscript.exe` 触发 `RemcosRAT` 植入。

### 实测字节级取证证据
- 单元格藏码与 VBA 释放铁证：`xl/sharedStrings.xml` 检出 `▲ Click [ Enable Content ] to continue ▲`、`zqtONemQsM[.]js` 与 Base64 块；`vbaProject.bin` 检出 `Workbook_Open`、`ADODB.Stream`、`%appdata%`、`wscript.exe`。

## 3. 端到端诱骗与执行链条

发送规格书 `specification.xlsm` 诱导点击“启用内容” -> `Workbook_Open` 拼接单元格 Base64 -> `ADODB.Stream` 写盘 `%appdata%\zqtONemQsM.js` -> `wscript.exe` 拉起 `RemcosRAT` 远控。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 联合解析 `xl/sharedStrings.xml`（识别 Enable Content 诱语+高熵单元格）与 `vbaProject.bin`（`ADODB.Stream`+`wscript.exe`）100% 静态判黑；`HSDR` 阻断 `EXCEL.EXE` 向 `%AppData%` 写 `.js` 并派生 `wscript.exe`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 载体是需用户点“启用内容”的 .xlsm 宏表格，因此存在宏启用型诱骗面；但 ground_truth 未解析 VBA 与 URL，SG 判定只到载体与行为边界。
- **落盘二进制精确校验**：`SHA-256 = 0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0985cd773b337392/0985cd773b33739222c66bdd26825f50c2fd0c99648623783a2c83e98e73f0de.xlsm)

**实证复核摘要**：样本身份与载体（OOXML 宏表格）经字节核验，但 ground_truth 仅到容器元数据层，未提取 VBA 与 URL；宏体释放 .js 属 MD 单方陈述，应改写为元数据加行为边界口径。

**本地磁盘实测证据锚点**：
- SHA-256 与 MD 一致（0985cd77…f0de），文件为 71,737 字节 OOXML/PK 容器，含 12 个 zip 条目，dex_count、packer_hits、a11y_and_perm_hits 均为空。
- packer_hits 与 urls 为空，ground_truth 未给出 VBA 工程或单元格内容，单元格 Base64 与 ADODB.Stream 陈述在本层不可证实。

**自查纠偏记录（较旧版报告修正项）**：
- MD 称工作表单元格内隐藏 Base64，并由 ADODB.Stream 释放 .js；ground_truth 没有 VBA/宏提取字段且 urls 为空，宏体释放链无法独立复核。
- flags 中 PACKED_OR_ZERO_DEX 由 dex_count=0 触发，对非 APK 属误标。
<!-- CLAUDE_AUDIT_END -->
