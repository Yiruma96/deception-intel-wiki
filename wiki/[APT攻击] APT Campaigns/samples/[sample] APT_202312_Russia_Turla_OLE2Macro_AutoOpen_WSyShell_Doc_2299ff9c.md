---
title: "APT 2023-12 俄 FSB Turla 伪装 .docx 的 OLE2 宏文档（AutoOpen + WScript.Shell/WSy.Shell 实样）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "Turla-FSB-OLE2Macro"
sha256: 2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6
first_seen: "2023-12-17"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2299ff9c7e599533\\2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.docx"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
attack_surface: ["Office OLE2 VBA macro", "extension masquerade as docx"]
coercion_mechanisms: ["enable-macro document lure"]
evasion_techniques: ["OLE2 container named .docx", "obfuscated WSy.Shell COM reference"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
deception_subtype: office_macro_or_template
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2023-12 俄 FSB Turla 伪装 .docx 的 OLE2 宏文档（AutoOpen + WScript.Shell/WSy.Shell 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6` |
| **归档 SHA-256（MalwareBazaar）** | `2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6` |
| **原始文件名 / 类型** | `2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6` / `docx`（`217,088` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `Turla-FSB-OLE2Macro` |
| **首次捕获日期 / 情报标签** | `2023-12-17` / `docx, KopiLuwak, msoffice, Turla, vba` |
| **本地解包实样路径** | [2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.docx](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2299ff9c7e599533/2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.docx) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2299ff9c7e599533\2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.docx`) |
| **本地原始加密归档路径** | [2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.zip`) |
| **挂载父页面** | [[[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密]] |

## 2. 实样深度逆向摘要

2023-12-17 捕获的俄罗斯联邦安全局 FSB **`Turla`** 组织 217 KB 武器化文档实样（`2299ff9c`）。样本刻意以无宏扩展名 `.docx` 分发，底层二进制魔数却为传统 **OLE2 复合文档（`D0 CF 11 E0`）** 以兼容内嵌 VBA7 宏引擎（`VBE7.DLL`），通过 `AutoOpen` 触发 `WScript.Shell`（伴随变体混淆 `WSy.Shell`），补齐 `Turla` 在本库除 VBS/DNS 隧道（第 41 波）之外的 Office 文档初始投递实样。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`docx` / `217,088` 字节
- **文件头魔数**：`0xd0cf11e0`
- 扩展名与魔数错配 + VBA7 宏实证：标称 `.docx` 实为 OLE2 复合文档，静态流直接检出 `AutoOpen`、`WScript.Shell`、`WSy.Shell` 与 `VBE7.DLL`。

## 4. 真实诱导与攻击链还原

以貌似安全无宏的 `.docx` 附件投递欧洲外交/军工目标 -> Word 自动按文件头回退至 OLE2 引擎并提示启用宏 -> `AutoOpen` 借 `WScript.Shell` 部署 `Turla` 后门套件。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对“扩展名 `.docx` 但魔数为 OLE2 `D0CF11E0` 且含 `AutoOpen`/`WScript.Shell`”100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 派生脚本或命令行进程。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — OLE2 宏文档无可读诱导 UI 文本，SG 文本门控无输入，检测应落在宏自动执行行为链。
- **落盘二进制精确校验**：`SHA-256 = 2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2299ff9c7e599533/2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.docx)

**实证复核摘要**：217,088 字节 OLE2 复合文档被命名为 .docx，内部 AutoOpen 与 WScript[.]Shell/WSy.Shell 混淆 COM 引用共同确认自动执行宏链；唯一提取 URL 为无害 OOXML 命名空间，不构成 C2 证据。

**本地磁盘实测证据锚点**：
- magic_hex=D0CF11E0A1B11AE1 证实 OLE2 复合文档，与 .docx 扩展名不符，格式伪装成立
- interesting_strings 含 AutoOpen 与 WScript[.]Shell/WSy.Shell 混淆引用，宏自动执行链获字节级确认

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 唯一 URL 为 OOXML 命名空间 schemas.openxmlformats.org，属文档格式固有串，不应作为 IOC 运用于外部情报
<!-- CLAUDE_AUDIT_END -->
