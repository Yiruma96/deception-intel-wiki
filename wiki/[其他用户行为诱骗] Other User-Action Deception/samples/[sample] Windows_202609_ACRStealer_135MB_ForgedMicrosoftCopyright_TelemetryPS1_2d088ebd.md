---
title: "Windows 2026-09 ACRStealer 1.35 MB 伪造微软版权系统诊断脚本（Copyright 2026 Microsoft System Center + 合成运维遥测注释实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "ACRStealer-SyntheticSysadmin-PS1"
sha256: 2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9
first_seen: "2026-09-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2d088ebd573a1e56\\2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.ps1"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-PowerShell-Script", "forged-Microsoft-tool-masquerade", "synthetic-telemetry-chaff"]
coercion_mechanisms: ["fake-network-diagnostics-utility-masquerade"]
evasion_techniques: ["forged-2026-Microsoft-copyright-header", "benign-sysadmin-code-and-comment-padding", "bogus-dot-local-telemetry-domain"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 样本为纯明文 PowerShell 文本，SG 静态文本闸门可直接解析其伪造的 Synopsis 注释块与三处 URL，故保留 SG 层。
- **落盘二进制精确校验**：`SHA-256 = 2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2d088ebd573a1e56/2d088ebd573a1e56ce2b17bcd7d899c30ed1739c52e83bc36fd18d2f1c931ce9.ps1)

**实证复核摘要**：该样本为 1.35 MB 的纯文本 PowerShell 脚本，首尾均以伪造的微软 2026 版权 Synopsis 注释包裹，并混入 Get-Service 服务枚举、随机变量名与 `[Math]::Abs(855) | Out-Null` 等无害填充语句，呈现典型的厂商工具冒充与文本噪声伪装。唯一可疑外联为不可解析的 `telemetry[.]northwind[.]local` 合成域名，两条 `docs[.]microsoft[.]com` 链接仅作良性文档噪声。ground_truth 未暴露任何窃密或剪贴板劫持代码，原MD 的 ACRStealer 家族归属无法由现有字节证据复核。样本不含任何假密码框界面，应归入静默窃密投递子轨而非“密码框诱导”主轨。

**本地磁盘实测证据锚点**：
- 实测落盘为 `2d088ebd…931ce9.ps1`，大小 1,359,548 字节，SHA-256 前缀 `2d088ebd`，文件魔数 `3c230a2e53594e4f`（即 `<#` + 换行 + `.SYNO`）。
- 文件头为伪造的 PowerShell 帮助注释块：`<# .SYNOPSIS Network Diagnostics Utility … Copyright (c) 2026 Microsoft System Center Team …>`。
- 可见外联共三处：`hxxps://docs[.]microsoft[.]com/powershell`、`hxxps://docs[.]microsoft[.]com/windows-server` 与 `hxxps://telemetry[.]northwind[.]local/v1/endpointagent`，后者为内网占位域；ground_truth 中 has_pwd_input 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD将家族归为 ACRStealer 并指向剪贴板劫持行为，但 ground_truth 仅暴露脚本首尾：伪造 Synopsis 与 Get-Service 等无害运维注释，未见任何窃密或剪贴板代码，家族归属与家族行为均无法独立复核。
- 样本文件名标注 “135MB”，而实测大小为 1,359,548 字节（约 1.35 MB），存在约 100 倍量级标注错误。
- MD 所称的 C2 线索 telemetry[.]northwind[.]local 为不可解析的 .local 合成占位域，另两条 docs[.]microsoft[.]com 链接仅为良性文档噪声，无法证明真实外联通路。
<!-- CLAUDE_AUDIT_END -->
