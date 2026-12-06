---
title: "Windows 2026-11 西语银行转账诱饵 Transferencia.xlsm（Workbook_Open + WScript.Shell + xmlhttp + ADODB.Stream 实样）"
type: sample-analysis
track: "高危权限诱导"
platform: "Windows"
family: "SpanishTransfer-Xlsm-Downloader"
sha256: "8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be"
first_seen: "2026-11-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8a8aafcfe245ff95\8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.xlsm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.zip"
parent_page: "[APT] Tortoiseshell虚构美国退伍军人招聘门户与猎头身份诱导下载求职应用及带宏表格植入后门案.md"
attack_surface: ["Windows-Excel-VBA-Macro", "Windows-XMLHTTP-ADODB-Dropper"]
coercion_mechanisms: ["spanish-bank-wire-transfer-receipt-urgency"]
evasion_techniques: ["randomized-wrapper-string-obfuscation", "workbook-open-auto-trigger"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-11 西语银行转账诱饵 Transferencia.xlsm（Workbook_Open + WScript.Shell + xmlhttp + ADODB.Stream 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be` |
| **归档 SHA-256（MalwareBazaar）** | `8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be` |
| **原始文件名 / 类型** | `Transferencia.xlsm` / `xlsm`（`285,980` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `SpanishTransfer-Xlsm-Downloader` |
| **首次捕获日期 / 情报标签** | `2026-11-24` / `xlsm` |
| **本地解包实样路径** | [8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.xlsm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8a8aafcfe245ff95/8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.xlsm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8a8aafcfe245ff95\8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.xlsm`) |
| **本地原始加密归档路径** | [8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8a8aafcfe245ff9590b59baf582b976b877b5d708a26f12549bb0b24bce046be.zip`) |
| **挂载父页面** | [[[APT] Tortoiseshell虚构美国退伍军人招聘门户与猎头身份诱导下载求职应用及带宏表格植入后门案]] |

## 2. 实样深度逆向摘要

2026-11-24 实时捕获的 285 KB 西班牙语银行电汇回单诱饵表格 **`Transferencia.xlsm`**。其 `vbaProject.bin` 通过 **`Workbook_Open`** 自动触发，完整串联经典四件套 COM 对象——**`WScript.Shell`、`microsoft.xmlhttp`、`Shell.Application`、`adodb.stream`**（并以 `UjWshShellio`/`RWshShellUi` 等随机前后缀包裹绕过简单字符串扫描），直指拉美与伊比利亚企业财务人员终端。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`xlsm` / `285,980` 字节
- 2026 年底依然活跃的财务宏四件套：`Workbook_Open` + `WScript.Shell` + `microsoft.xmlhttp` + `adodb.stream` + `Shell.Application`，证明尽管微软默认阻断网源宏，攻击者仍通过财务电汇紧迫感诱导用户手动解除保护。

## 4. 真实诱导与攻击链还原

冒充大额银行汇款回执发送 `Transferencia.xlsm` -> 财务人员在焦急核账心理下手动解除“受保护视图”并启用宏 -> VBA 经 `xmlhttp`+`adodb.stream` 落地并运行远控/窃密载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 解析 `.xlsm` `vbaProject.bin` 静态命中 `Workbook_Open` + `microsoft.xmlhttp` + `adodb.stream` + `WScript.Shell`；`HSDR` 在 `EXCEL.EXE` 发起外部下载并落地运行脚本/EXE 时强阻断。
