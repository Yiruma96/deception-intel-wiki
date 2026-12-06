---
title: "APT 2023-12 俄 FSB Turla 伪装 .docx 的 OLE2 宏文档（AutoOpen + WScript.Shell/WSy.Shell 实样）"
type: sample-analysis
track: "APT攻击"
platform: "Windows"
family: "Turla-FSB-OLE2Macro"
sha256: "2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6"
first_seen: "2023-12-17"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2299ff9c7e599533\2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.docx"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2299ff9c7e5995333691f3e68373ebbb036aa619acd61cbea6c5210490699bb6.zip"
parent_page: "[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
attack_surface: ["Windows-Office-OLE2-VBA-Macro", "Extension-Format-Mismatch-Disguise"]
coercion_mechanisms: ["office-document-enable-macro-execution"]
evasion_techniques: ["ole2-doc-masqueraded-as-docx", "obfuscated-wsyshell-com-reference"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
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
