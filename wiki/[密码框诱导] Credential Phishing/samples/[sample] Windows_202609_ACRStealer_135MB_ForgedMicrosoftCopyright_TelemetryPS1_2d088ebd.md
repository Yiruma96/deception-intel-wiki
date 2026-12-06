---
title: "Windows 2026-09 ACRStealer 1.35 MB 伪造微软版权系统诊断脚本（Copyright 2026 Microsoft System Center + 合成运维遥测注释实样）"
type: sample-analysis
track: "密码框诱导"
platform: "Windows"
family: "ACRStealer-SyntheticSysadmin-PS1"
sha256: "2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9"
first_seen: "2026-09-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2d088ebd573a1e56\2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.ps1"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.zip"
parent_page: "[事件] ACR Stealer 滥用Steam社区DDR C2与CVE-2024-21412窃密木马.md"
attack_surface: ["Windows-PowerShell-Credential-Stealer", "AI-Synthetic-Benign-Code-Camouflage"]
coercion_mechanisms: ["fake-microsoft-network-diagnostics-utility-masquerade"]
evasion_techniques: ["forged-microsoft-2026-copyright-synopsis-header", "135mb-synthetic-gpo-powerbi-enterprise-telemetry-chaff", "benign-docs-microsoft-url-padding"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
---

# Windows 2026-09 ACRStealer 1.35 MB 伪造微软版权系统诊断脚本（Copyright 2026 Microsoft System Center + 合成运维遥测注释实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9` |
| **归档 SHA-256（MalwareBazaar）** | `2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9` |
| **原始文件名 / 类型** | `2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.bin` / `ps1`（`1,359,548` B） |
| **所属赛道 / 平台 / 家族** | `密码框诱导` / `Windows` / `ACRStealer-SyntheticSysadmin-PS1` |
| **首次捕获日期 / 情报标签** | `2026-09-24` / `ACRStealer, AnimateClipper, ClearFake, Clipper, Loader, ps1, webdav, ZigClipper` |
| **本地解包实样路径** | [2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.ps1](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2d088ebd573a1e56/2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.ps1) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2d088ebd573a1e56\2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.ps1`) |
| **本地原始加密归档路径** | [2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.zip`) |
| **挂载父页面** | [[[事件] ACR Stealer 滥用Steam社区DDR C2与CVE-2024-21412窃密木马]] |

## 2. 实样深度逆向摘要

2026-09-24 实时捕获的极具对抗启发性的 1.35 MB **`ACRStealer` 合成微软运维脚本伪装实样**（`2d088ebd`，同期见 1.46 MB 与 1.36 MB 同日多态变种）。该样本采用全新的 **“企业级合规运维文本拟态”** 逃逸范式：开头伪造标准 PowerShell 帮助头 **`<# .SYNOPSIS Network Diagnostics Utility ... Copyright (c) 2026 Microsoft System Center Team All rights reserved. #>`** 并嵌入 `docs[.]microsoft[.]com/powershell` 白链，通篇穿插数万行由自动化生成器/LLM 批量合成的逼真企业运维注释（`# Reconciling Group Policy preference deltas.`、`# Tracing Power BI dataset refresh lineage.`、`[Math]::Abs(855) | Out-Null`），企图同时欺骗传统机器学习分类器与缺乏深层语义剥离的 AI 审核模型！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`ps1` / `1,359,548` 字节
- **提取网络指标（已去活）**：`hxxps://docs[.]microsoft[.]com/powershell, hxxps://docs[.]microsoft[.]com/windows-server, hxxps://telemetry[.]northwind[.]local/v1/endpointagent`
- 合成企业运维语料反 AI/ML 分类实证：1,359,548 字节中绝大多数为伪造 Microsoft 2026 版权声明与 Group Policy/Power BI 合法运维注释，专门拉低“恶意文本概率分”。
- 同日批量多态体积扰动：同日捕获 `1.35 MB`、`1.36 MB`、`1.46 MB` 三个独立哈希，证实产线按每次投递动态重排合法企业运维语料块。

## 4. 真实诱导与攻击链还原

借伪装系统网络诊断脚本或 ClickFix 落地执行 -> 凭借微软版权头与海量合规运维注释躲避静态网关与简单 LLM 审查 -> 解密执行内嵌 `ACRStealer` 窃取浏览器密码与加密钱包。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 必须先剥离全部 `#` / `<# ... #>` 注释与无副作用 `| Out-Null` 死语句，且明确将“无有效微软真实 Authenticode 签名却声明 `Copyright Microsoft` 的 MB 级 `.ps1`”标为高危伪造特征；`HSDR` 阻断 PowerShell 内存加载窃密体。
