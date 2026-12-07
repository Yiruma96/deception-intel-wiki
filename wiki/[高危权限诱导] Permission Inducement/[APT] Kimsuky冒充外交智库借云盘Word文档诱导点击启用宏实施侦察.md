---
title: "[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察"
category: "[高危权限诱导] Permission Inducement"
prefix: "[APT]"
hop: "Hop-62A"
region: "北美、欧洲及亚洲外交智库与研究机构"
date: "2023-05"
created: "2026-12-06"
tags:
  - "高危权限诱导"
  - "Hop-62A"
  - "端侧界面诱骗"
  - "APT"
---

# [APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察

## 0. §四.4 界面诱骗一句话自检

> 智库专家打开冒充外交学者发来的OneDrive Word文档后，在Office黄色安全横幅界面被文档内容提示诱导点击“启用内容”执行恶意宏，部署ReconShark侦察木马。

## 1. 事件与界面诱骗概述

- **所属批次**：`Hop-62A` ｜ **活跃地区**：北美、欧洲及亚洲外交智库与研究机构 ｜ **时间**：`2023-05`
- **核心摘要**：Kimsuky在BabyShark与ReconShark行动中冒充核安全与外交学者发送高仿真邀请邮件，引导目标通过OneDrive下载Word诱饵文档并点击Office安全栏启用宏内容，借此收集端侧防护与硬件情报。

## 2. 端侧用户诱导行为链（四步法）

1. 冒充外交安全专家发送高度定制化的核政策议题邮件 → 2. 受害者点击OneDrive链接下载并打开Word诱饵文档 → 3. 按文档提示点击Office黄色横幅启用宏内容 → 4. 恶意宏部署ReconShark并无文件回传系统与杀软信息

## 3. 一手通报与诱骗话术原话

> ReconShark is actively delivered to specifically targeted individuals through spear-phishing emails, OneDrive links leading to document downloads, and the execution of malicious macros.

## 4. 端侧检测与防御建议（SG + HSDR + Page-Tagger + 3B Agent）

端侧应通过组策略全局阻断来自互联网与云盘下载Office文档的宏自动启用选项，并对Word进程异常派生的脚本和外联行为实时阻断。

## 5. 一手核验信源

1. [SentinelOne Labs: Kimsuky Evolves Reconnaissance Capabilities in New Global Campaign (ReconShark)](https://www.sentinelone.com/labs/kimsuky-evolves-reconnaissance-capabilities-in-new-global-campaign/)
2. [Palo Alto Networks Unit 42: New BabyShark Malware Targets U.S. National Security Think Tanks](https://unit42.paloaltonetworks.com/new-babyshark-malware-targets-u-s-national-security-think-tanks/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] CrossPlatform_202412_Metasploit_InvoiceDOCM_DualOS_ExecuteForWindowsAndOSX_59657f45|Cross-Platform 2024-12 Metasploit（首次入库双系统宏框架）跨平台发票 invoice.docm（单文档同时内置 ExecuteForWindows 与 ExecuteForOSX 双路投递实样）]]（`2024-12-19` | `Cross-Platform` | `59657f453701`）
- [[samples/[sample] Windows_202605_TrickBot_SWIFT2024_ZeroVBA_OOXMLRemoteTemplate_DOCX_12898ccc|Windows 2026-05 TrickBot 国际汇款单 SWIFT2024001013.docx（零 VBA 宏 + OOXML 远程模板注入短链实样）]]（`12898ccc6a9c` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202611_DarkTortilla_CommercialInvoice_OpenAIChatGPT_C2PA_DOC_77dfa993|Windows 2026-11 DarkTortilla 商业发票 3.52 MB .doc（实测内嵌 OpenAI ChatGPT gpt-image C2PA + IPTC AI 生成溯源证书铁证）]]（`77dfa9938c2a` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202501_ReverseShell_141MB_Docm_StartupDrop_BacktickDnsSystem_221292a9|Windows 2025-01 1.41 MB 反弹 Shell 宏文档（AutoOpen+Document_Open 双触发 + 反引号混淆写入 Startup/DnsSystem.exe 实样）]]（`221292a9f77f` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_202506_QuasarRAT_PO061225_Docm_GitHubRawZip_WScript_c2b78e27|Windows 2025-06 QuasarRAT 采购单宏文档 PO061225.docm（VBA 直拉 GitHub Raw microsoft.zip 并调 wscript 实样）]]（`c2b78e277970` · `Windows` · 本地实样已落盘）
- [[samples/[sample] Windows_XWorm_202607_EquipmentAnalysis_DocumentOpen_DOCM_9e1c3817|Windows 2026-07 XWorm 设备分析宏文档 qm_equipment_analysis_v2-0002.docm（1.24MB Document_Open + ADODB 实样）]]（`9e1c3817c2b4`，`Windows`，永久落盘验证）
