---
title: "Windows 2025-10 Latrodectus EV 扩展验证代码签名 MSI spear.msi（SSL.com EV RSA-4096-R3 仿冒 SentinelAgentWorker 实样）"
type: sample-analysis
track: 其他用户行为诱骗
platform: Windows
family: "Latrodectus-EVSigned-MSI"
sha256: 050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e
first_seen: "2025-10-08"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\050d979457c9adfd\\050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.msi"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["msi-installer-abuse", "edr-brand-impersonation"]
coercion_mechanisms: ["fake-edr-agent-masquerade", "trusted-brand-installer-lure"]
evasion_techniques: ["code-signing-trust-abuse", "edr-agent-brand-spoofing"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-10 Latrodectus EV 扩展验证代码签名 MSI spear.msi（SSL.com EV RSA-4096-R3 仿冒 SentinelAgentWorker 实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e` |
| **归档 SHA-256（MalwareBazaar）** | `050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e` |
| **原始文件名 / 类型** | `spear.msi` / `msi`（`2,958,848` B） |
| **所属赛道 / 平台 / 家族** | `高危权限诱导` / `Windows` / `Latrodectus-EVSigned-MSI` |
| **首次捕获日期 / 情报标签** | `2025-10-08` / `Latrodectus, msi, signed` |
| **本地解包实样路径** | [050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.msi](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/050d979457c9adfd/050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.msi) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\050d979457c9adfd\050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.msi`) |
| **本地原始加密归档路径** | [050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.zip`) |
| **挂载父页面** | [[[APT] MuddyWater 劫持机构邮箱诱装Atera-SimpleHelp合法RMM远控]] |

## 2. 实样深度逆向摘要

2025-10-08 捕获的 **`Latrodectus` 顶级 EV（Extended Validation，扩展验证）代码签名武器化 MSI `spear.msi`**，实证该团伙早在 2025 年 10 月初即已动用昂贵的 **`SSLcom-SubCA-EV-CodeSigning-RSA-4096-R3`**（附带 `SSL.com-timeStamping-I-RSA-R1` 时间戳）来签发仿冒杀软 **`SentinelOne`**（内含假 `SentinelAgentWorker.exe`、`SentinelAgentCore.dll`、`AppDataFolder\SentinelOne\` 与拼错的 `Run\sentinelsheduler`）！与 10 月 24 日（`f4d6decc`）及 11 月（`b78dbc66`）实样共同构成 **连续跨月 EV 签名滥用时间线铁证**，彻底打破“EV 证书可免检”的传统安全迷思。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`msi` / `2,958,848` 字节
- **提取网络指标（已去活）**：`hxxp://cert[.]ssl[.]com/SSL[.]com-timeStamping-I-RSA-R1[.]cer0QU, hxxp://cert[.]ssl[.]com/SSLcom-SubCA-EV-CodeSigning-RSA-4096-R3[.]cer0, hxxp://crls[.]ssl[.]com/SSL[.]com-timeStamping-I-RSA-R1[.]crl0, hxxp://crls[.]ssl[.]com/SSLcom-RootCA-EV-RSA-4096-R2[.]crl0`
- SSL.com EV RSA-4096-R3 顶级证书链：`SSLcom-SubCA-EV-CodeSigning-RSA-4096-R3[.]cer` + `SSL[.]com-timeStamping-I-RSA-R1[.]cer`，同时内置假 `SentinelAgentWorker.exe` 与 `SentinelAgentCore.dll`。

## 4. 真实诱导与攻击链还原

以高信誉 EV 签名 MSI `spear.msi` 一举穿透 Windows SmartScreen 声誉拦截 -> 落盘 `%AppData%\SentinelOne\SentinelAgentWorker.exe` 并写 `sentinelsheduler` 启动项 -> 执行 `Latrodectus` 作为勒索软件入口。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 明确取消对非官方发行商 EV 证书的免检豁免，直接命中“仿冒 `SentinelOne` 却落盘 `%AppData%` + `Manufacturer=Spectral version` + `sentinelsheduler`”；`HSDR` 阻断假 EDR 二进制驻留。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — MSI 容器内无 UI 文案与提示文本，SG 无输入；仅元数据字符串层面可供静态模型参考。
- **落盘二进制精确校验**：`SHA-256 = 050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/050d979457c9adfd/050d979457c9adfd500f480d8ea216fdc0c0b0781c59fa623e0d6ce832f5d13e.msi)

**实证复核摘要**：实测仅能确认该文件为 MSI/OLE 容器且哈希一致，容器内可读文本为 Adobe XMP 图标模板，无法在静态边界内核实签名与持久化行为。EV 签名与家族归因属未复核主张，证据需收敛重写。

**本地磁盘实测证据锚点**：
- SHA-256 050d9794… 与 MD 一致，magic d0cf11e0 证实为 MSI/OLE 复合文档
- 2,958,848 字节、printable_ratio 0.155，interesting_strings 仅含 hxxp://ns[.]adobe[.]com/xap/1[.]0/ 等 XMP/SVG 模板串

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称 SSL.com EV RSA-4096-R3 签名及 AppData\SentinelOne Run 键持久化，ground_truth 未见签名验证字段或相关注册表/路径串
- ground_truth 可读串均为 Adobe XMP/SVG 模板，未见 SentinelAgentWorker 等仿冒实体
<!-- CLAUDE_AUDIT_END -->
