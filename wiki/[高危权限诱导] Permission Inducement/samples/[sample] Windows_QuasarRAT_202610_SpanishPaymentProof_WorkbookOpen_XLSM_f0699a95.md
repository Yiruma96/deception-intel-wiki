---
title: "Windows 2026-10 QuasarRAT 西语付款凭证宏表格 Comprobante.de.Pago.xlsm（Workbook_Open + ADODB/XMLHTTP 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Windows"
family: "QuasarRAT"
sha256: "f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774"
first_seen: "2026-10-23"
source_pool: "live_malwarebazaar"
parent_event: "[事件] DarkGate经Microsoft_Teams外部私聊与Excel启用编辑AutoIt远控链.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f0699a95fc39bed9\f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.xlsm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.zip"
attack_surface: ["Windows-Office-XLSM-VBA-Macro", "Windows-EnableContent-Permission-Lure"]
coercion_mechanisms: ["spanish-proof-of-payment-excel-lure", "office-enable-content-macro-prompt"]
evasion_techniques: ["vba-workbook-open-autoexec", "obfuscated-wshshell-var-names", "adodb-stream-xmlhttp-dropper"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Windows 2026-10 QuasarRAT 西语付款凭证宏表格 Comprobante.de.Pago.xlsm（Workbook_Open + ADODB/XMLHTTP 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774` |
| **原始交付文件名 / 归档** | `Comprobante.de.Pago.xlsm` |
| **归属家族 / 赛道** | `QuasarRAT` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-10-23`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `226,688` 字节 |
| **本地落盘路径（永久留存）** | [f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.xlsm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f0699a95fc39bed9/f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.xlsm) |
| **本地归档路径** | [f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f0699a95fc39bed963289229b613f2b4684ed034e28f8b355fe0b6825a01e774.zip) |
| **父级事件档案** | [[[事件] DarkGate经Microsoft_Teams外部私聊与Excel启用编辑AutoIt远控链]] |

## 2. 核心发现摘要

2026-10-23 捕获的西班牙语付款凭证宏工作簿 `Comprobante.de.Pago.xlsm`（221 KB，24 个 OOXML 成员，`QuasarRAT` 关联）。作为本库首批直接解剖 `xl/vbaProject.bin` 的真实 `.xlsm` 宏权限诱导样本，文件实测在 `Workbook_Open` 自动宏中构造混淆变量 `ThfWshShellubjC` / `YhzWshShelluz` 调用 `WScript.Shell`、`Shell.Application`、`XMLHTTP` 与 `ADODB.Stream`，在受害者点击 Excel 顶部黄色“启用内容（Enable Content）”横幅瞬间静默拉取并部署 `QuasarRAT` 远控。

## 3. 逆向与静态结构实证

- VBA 核心行为全链命中：解析 `xl/vbaProject.bin` 直接检出 `Workbook_Open`、`CreateObject`、`WScript.Shell`、`Shell.Application`、`XMLHTTP` 与 `ADODB.Stream` 完整宏下载执行链。
- 财务单据高危诱导：西语 `Comprobante.de.Pago.xlsm`（付款凭证）配合模糊内容提示诱使企业出纳解除受保护视图并点击“启用宏”。

## 4. 完整诱导与攻击链还原

财务邮件附带 `Comprobante.de.Pago.xlsm` -> 打开后诱导解除保护并点击“启用内容” -> `Workbook_Open` 自动触发 `XMLHTTP` + `ADODB.Stream` 下载并经 `Shell.Application`/`WScript.Shell` 启动 `QuasarRAT` 接管桌面与凭据。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-Office-XLSM-VBA-Macro`, `Windows-EnableContent-Permission-Lure`
- **诱导心理机制**：`spanish-proof-of-payment-excel-lure`, `office-enable-content-macro-prompt`
- **对抗逃逸特征**：`vba-workbook-open-autoexec`, `obfuscated-wshshell-var-names`, `adodb-stream-xmlhttp-dropper`
- **分层落地判定**：`SG` 针对下载来源 `.xlsm` 的 `vbaProject.bin` 同时出现 `Workbook_Open` + `WScript.Shell`/`Shell.Application` + `XMLHTTP`/`ADODB.Stream` 直接静态判黑；`page-tagger` 识别表格内假提醒“请点击上方启用内容查看加密账单”；`HSDR` 阻断 `EXCEL.EXE` 派生脚本/网络落地子进程。
