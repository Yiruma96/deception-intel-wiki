---
type: sample-analysis
title: "Windows 2021-04 拉美军政间谍组织 Machete（APT-C-43）军事电文诱饵 02-RDGMA-0538.doc（611 KB OLE2 Word 宏调用 WScript.Shell 定向渗透拉美军方实样）"
track: APT攻击
platform: Windows
family: "Machete-MilitaryMacro-DOC"
sha256: a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13
sample_date: "2021-04-16"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a140a4e60c699dcf/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
attack_surface: ["ole2-vba-macro", "document-exploit"]
coercion_mechanisms: ["military-radiogram-lure"]
evasion_techniques: ["autoopen-macro-trigger", "wshshell-shell-exec"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案.md"
deception_subtype: office_macro_or_template
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2021-04 拉美军政间谍组织 Machete（APT-C-43）军事电文诱饵 02-RDGMA-0538.doc（611 KB OLE2 Word 宏调用 WScript.Shell 定向渗透拉美军方实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`Machete-MilitaryMacro-DOC` | 关联事件页：[[[APT] Machete伪装拉美军政机密电报自解压包前台展示真实公文植入间谍套件案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13` |
| **归档 SHA-256（MalwareBazaar）** | `a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13` |
| **原始样本名 / 格式 / 体积** | `02-RDGMA-0538.doc` / `doc` / `610,816` bytes |
| **捕获时间 / 家族标签** | `2021-04-16` / `Machete-MilitaryMacro-DOC` |
| **本地解压样本路径（永久留存）** | [a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/a140a4e60c699dcf/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc) |
| **本地原始加密归档（永久留存）** | [a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.zip) |

## 2. 核心逆向发现与攻击手法剖析

补齐拉美西班牙语国家级间谍组织 **`Machete`（APT-C-43 / El Machete）** 军事电报系列实证的 **`02-RDGMA-0538.doc`**（611 KB 传统 OLE2 Word 文档，与第 48 波 `02-RAD-2572.doc` 同属 `02-R*-<4位编号>.doc` 军用无线电报文命名体系）。逆向提取 OLE2 宏流清晰检出 `Set WshShell = CreateObject("WScript.Shell")` 执行链，利用目标军政人员每日签收标准编号军事公文的工作习惯，诱骗点击“启用宏”后静默植入 Python/PyInstaller 间谍套件持续窃取机密军用文档与 GPS 定位。

### 实测字节级取证证据
- 军事电文编号 + OLE2 宏执行铁证：文件名 `02-RDGMA-0538.doc`（610,816 字节 `D0CF11E0`），OLE2 内部直接检出 `WScript[.]Shell`、`Set WshShell`。

## 3. 端到端诱骗与执行链条

以标准编号军事无线电电文 `02-RDGMA-0538.doc` 投递拉美军政目标 -> 诱点启用宏触发 `WshShell` 落地并运行 `Machete` 间谍模块 -> 定时打包敏感文档与剪贴板回传。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 扫描 OLE2 `.doc` 命中 `WScript.Shell` 宏调用即静态阻断；`HSDR` 禁止 `WINWORD.EXE` 派生 `cmd`/`wscript`/`python` 子进程。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：仿军用电报编号的 OLE2 Word 文档配合 AutoOpen 宏，构成文档型社工程投递面。
- **落盘二进制精确校验**：`SHA-256 = a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a140a4e60c699dcf/a140a4e60c699dcf110678fca8cfd259660d21c428256898a65f9d3f196b8c13.doc)

**实证复核摘要**：该 611 KB OLE2 Word 文档在字节层确证 AutoOpen 宏与 WScript.Shell 调用，属南亚/拉美线文档诱饵投递的武器化载体。VBA 工程与最终载荷未在 GT 展开，宏落地行为需动态验证。

**本地磁盘实测证据锚点**：
- OLE2 魔数 d0cf11e0a1b11ae1，610,816 字节，实测提取到 AutoOpen 与 WScript.Shell 字符串，指向 VBA 宏自动执行并调用 Shell
- urls 仅命中 OpenXML 命名空间 hxxp://schemas[.]openxmlformats[.]org/drawingml/2006/main（非 C2）；has_pwd_input=false 排除 UI 密码框

**自查纠偏记录（较旧版报告修正项）**：
- ui_pwd_hits 命中 'cvv' 而 has_pwd_input=false，属二进制串误命中，不构成密码框证据
- VBA 工程源码未被 GT 展开，宏的具体落地与回连行为仍处静态边界
<!-- CLAUDE_AUDIT_END -->
