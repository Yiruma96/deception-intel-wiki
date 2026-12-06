---
title: "Windows 2026-07 XWorm 设备分析宏文档 qm_equipment_analysis_v2-0002.docm（1.24MB Document_Open + ADODB 实样）"
type: sample_analysis
track: "高危权限诱导"
platform: "Windows"
family: "XWorm"
sha256: "9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e"
first_seen: "2026-07-21"
source_pool: "live_malwarebazaar"
parent_event: "[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察.md"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9e1c3817c2b4f5af\9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.docm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.zip"
attack_surface: ["Windows-Office-DOCM-VBA-Macro", "Windows-EnableContent-Permission-Lure"]
coercion_mechanisms: ["industrial-equipment-analysis-report-lure", "office-enable-macros-prompt"]
evasion_techniques: ["vba-document-open-autoexec", "1.24mb-docm-embedded-payload", "expandenvironmentstrings-adodb-drop"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
---

# Windows 2026-07 XWorm 设备分析宏文档 qm_equipment_analysis_v2-0002.docm（1.24MB Document_Open + ADODB 实样）

> **实测定位**：Wave 41 真实在野/权威归档样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e` |
| **原始交付文件名 / 归档** | `qm_equipment_analysis_v2-0002.docm` |
| **归属家族 / 赛道** | `XWorm` / **高危权限诱导**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-07-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `1,276,048` 字节 |
| **本地落盘路径（永久留存）** | [9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/9e1c3817c2b4f5af/9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.docm) |
| **本地归档路径** | [9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/9e1c3817c2b4f5aff5b8ed5288fca53df1ad392022c2fa3b609e0103ec2ae08e.zip) |
| **父级事件档案** | [[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]] |

## 2. 核心发现摘要

2026-07-21 捕获的工业/质检主题 Word 宏文档 `qm_equipment_analysis_v2-0002.docm`（1.24 MB，15 个 OOXML 成员，`XWorm` 关联）。解剖 `word/vbaProject.bin` 与 `word/vbaData.xml` 实测检出 `Document_Open`、`CreateObject`、`wscript.shell`、`ADODB.Stream` 与 `ExpandEnvironmentStrings`，通过 1.24 MB 充实文档体量伪装真实工程设备质检分析报告，诱导工程师启用宏后静默释放运行 `XWorm`。

## 3. 逆向与静态结构实证

- VBA 释放链路清晰：`word/vbaProject.bin` 明确命中 `Document_Open`、`CreateObject`、`wscript.shell`、`ADODB.Stream` 与 `expandenvironmentstrings`（定位 `%TEMP%`/`%APPDATA%` 落盘目录）。
- 工业质检垂直社工：`qm_equipment_analysis_v2-0002.docm` 带有版本号与质检（QM）编号，专门面向制造与工程研发人员。

## 4. 完整诱导与攻击链还原

以设备质量分析报告发送 `.docm` -> 诱导点击 Word “启用内容” -> `Document_Open` 借 `ExpandEnvironmentStrings` + `ADODB.Stream` 写出内嵌/远程载荷并由 `WScript.Shell` 唤醒 `XWorm`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `HSDR`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-Office-DOCM-VBA-Macro`, `Windows-EnableContent-Permission-Lure`
- **诱导心理机制**：`industrial-equipment-analysis-report-lure`, `office-enable-macros-prompt`
- **对抗逃逸特征**：`vba-document-open-autoexec`, `1.24mb-docm-embedded-payload`, `expandenvironmentstrings-adodb-drop`
- **分层落地判定**：`SG` 扫描 `word/vbaProject.bin` 检出 `Document_Open + ADODB.Stream + WScript.Shell` 强组合；`HSDR` 阻断 `WINWORD.EXE` 落盘脚本/可执行体并派生子进程；`page-tagger` 与 `3B-Agent` 联合识别宏诱导页面。
