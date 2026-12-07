---
type: sample-analysis
title: "Cross-Platform 2024-12 Metasploit（首次入库双系统宏框架）跨平台发票 invoice.docm（单文档同时内置 ExecuteForWindows 与 ExecuteForOSX 双路投递实样）"
track: 其他用户行为诱骗
platform: Cross-Platform
family: "Metasploit-DualOS-DOCM"
sha256: 59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004
sample_date: "2024-12-19"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59657f4537018aa3/59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.docm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["office-document", "vba-macro"]
coercion_mechanisms: ["invoice-lure"]
evasion_techniques: ["dual-os-vba-branching"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Cross-Platform 2024-12 Metasploit（首次入库双系统宏框架）跨平台发票 invoice.docm（单文档同时内置 ExecuteForWindows 与 ExecuteForOSX 双路投递实样）

> 归属主线：`高危权限诱导` | 平台：`Cross-Platform` | 家族：`Metasploit-DualOS-DOCM` | 关联事件页：[[[APT] Kimsuky冒充外交智库借云盘Word文档诱导点击启用宏实施侦察]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004` |
| **归档 SHA-256（MalwareBazaar）** | `59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004` |
| **原始样本名 / 格式 / 体积** | `invoice.docm` / `docm` / `85,507` bytes |
| **捕获时间 / 家族标签** | `2024-12-19` / `Metasploit` |
| **本地解压样本路径（永久留存）** | [59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/59657f4537018aa3/59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.docm) |
| **本地原始加密归档（永久留存）** | [59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.zip) |

## 2. 核心逆向发现与攻击手法剖析

2024-12-19 捕获的 **全库首例跨 Windows 与 macOS 双系统武器化 Word 宏实样——`Metasploit` 发票文档 `invoice.docm`**（85.5 KB）。文档前台展示经典版本兼容诱导话术 `Attention! This document was created by a newer version of Microsoft Office. Macros must be enabled to display the contents of the document.`，内嵌 15.8 KB `vbaProject.bin` 同时实现了 **`ExecuteForWindows`** 与 **`ExecuteForOSX`** 两条条件编译/运行期分流路径（集成经典的 Motobit `Base64Decode` 解码器将内嵌载荷离线解码落盘为 `.exe` 或 macOS 执行体），一次群发即可通吃企业内的 Windows 与 Mac 双端终端！

### 实测字节级取证证据
- 双平台宏分支与离线解码铁证：`AutoOpen`、`ExecuteForOSX`、`ExecuteForWindows`、`Base64Decode`、`WScript[.]Shell`、`'.exe'`（85,507 字节）。

## 3. 端到端诱骗与执行链条

以“新版 Office 创建需启用宏”发票诱骗打开 `invoice.docm` -> `AutoOpen` 按宿主操作系统自动分流 `ExecuteForWindows` 或 `ExecuteForOSX` -> 离线解码内嵌载荷落地运行 `Metasploit` 会话。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `.docm` 含 `ExecuteForOSX`/`ExecuteForWindows` + `Base64Decode` + `WScript.Shell` 100% 静态判黑；`HSDR` 在 Windows/macOS 双端统一阻断 Office 进程向临时目录写可执行文件并拉起。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — 样本为 OOXML 宏文档，没有 UI 密码框，ground_truth 也未固化任何文档文本或 URL，因此 SG（语义守卫）层不适用。
- **落盘二进制精确校验**：`SHA-256 = 59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/59657f4537018aa3/59657f4537018aa3621450282e9a973895e33e6f236f4f644769a505c498c004.docm)

**实证复核摘要**：跨平台发票宏文档在 ground_truth 中仅呈现为含 19 个条目的 OOXML 容器，无双系统宏分支或内嵌 PE 的实测证据；按口径应从权限诱导改挂到宏投递子轨，静态边界为容器元数据。

**本地磁盘实测证据锚点**：
- docm 容器含 19 个条目，dex_count=0、urls 为空、a11y 与 manifest 权限均为空，likely_packed_or_zero_dex=true
- 除文档容器元数据外，ground_truth 未提取任何明文字符串或投递 URL，静态可判面仅限文件类型与容器结构

**自查纠偏记录（较旧版报告修正项）**：
- 批次将其归入[高危权限诱导]，但实样为跨平台 Office 宏投递器，应改挂到 office_macro_or_template 子轨
- MD 称样本内置 ExecuteForWindows/ExecuteForOSX 分支与 Motobit base64 PE，但 ground_truth 仅见 19 个 OOXML 条目、0 URL、0 权限，宏逻辑未获实测复核
<!-- CLAUDE_AUDIT_END -->
