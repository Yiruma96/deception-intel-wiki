---
type: sample-analysis
title: "Windows 2026-11 PureLogsStealer 银行电汇单 NovSwift60098.js（第 3 例显式大模型工程化注释 JS：Execution context factory + Step 1–3 拉取 secured_stub.ps1 实样）"
track: 其他用户行为诱骗
platform: Windows
family: "PureLogsStealer-LLMModular-JS"
sha256: 3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4
sample_date: "2026-11-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3cceaef4d3477401/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "Remote-PowerShell-Stager"]
coercion_mechanisms: ["swift-wire-finance-lure-filename-only"]
evasion_techniques: ["raw-ip-http-staging", "clean-modular-js-zero-obfuscation"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2026-11 PureLogsStealer 银行电汇单 NovSwift60098.js（第 3 例显式大模型工程化注释 JS：Execution context factory + Step 1–3 拉取 secured_stub.ps1 实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`PureLogsStealer-LLMModular-JS` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4` |
| **归档 SHA-256（MalwareBazaar）** | `3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4` |
| **原始样本名 / 格式 / 体积** | `NovSwift60098-QX7876-655-NY700095675-BT67654367902047-V646331-573579-Y797.js` / `js` / `3,750` bytes |
| **捕获时间 / 家族标签** | `2026-11-25` / `PureLogsStealer` |
| **本地解压样本路径（永久留存）** | [3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.js](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3cceaef4d3477401/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.js) |
| **本地原始加密归档（永久留存）** | [3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-25 实时捕获的 **全库第 3 例实锤由大语言模型（LLM）按软件工程范式直接编写的零混淆恶意加载器**——`PureLogsStealer` 银行电汇水单诱饵 **`NovSwift60098-QX7876-655-NY70009.js`**（3,750 字节）。通篇采用极其工整的 `'use strict'` IIFE、清晰的语义函数名（`makeContext`、`prepareFolder`、`fetchContent`、`persistAndExecute`）以及典型 LLM 分步注释横幅（`// ---- Execution context factory ----`、`// ---- Step 1: make sure the target folder exists ----`、`// ---- Step 2: fetch the remote content ----`、`// ---- Step 3: persist the payload and execute it ----`），毫无传统加密或垃圾填充，直接从 `hxxp://173[.]231[.]39[.]107/eminem/secured_stub[.]ps1` 拉取 3.79 MB 二阶段（与第 47 波 `5911fd63` 及同日 `fe2dad70` 同源）写入 `C:\Temp\<随机8位Base36>.ps1` 并静默执行！再次用铁证揭示：**黑产正故意采用“零混淆+教科书级 LLM 代码风格”以击穿基于高熵和混淆度的传统启发式检测！**

### 实测字节级取证证据
- LLM 工程化注释与函数工厂铁证：`// ---- Execution context factory ----`、`function makeContext(url, dir, retries)`、`// ---- Step 1..3 ----`、`defaultContext()` 指向 `hxxp://173[.]231[.]39[.]107/eminem/secured_stub[.]ps1`。
- 零混淆静默执行铁证：`state.shell.Run('powershell.exe -nop -ep bypass -file "' + filePath + '"', 0, ...)`。

## 3. 端到端诱骗与执行链条

以 SWIFT 跨境汇款水单 `NovSwift60098...js` 诱骗企业财务双击 -> 零混淆低熵 JS 躲过基于熵值/混淆特征的 AV -> 下载 `secured_stub.ps1` 落盘 `C:\Temp\*.ps1` 并静默执行 -> 植入 `PureLogsStealer` 盗取浏览器/邮箱/加密钱包凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 与 `3B-Agent` 绝不能仅依赖“高熵/混淆度”判黑，必须基于语义能力图直接判定“外网 WSH `.js` 组合 `MSXML2.XMLHTTP` + `FileSystemObject` 写 `.ps1` + `WScript.Shell.Run('powershell -ep bypass')`”；`HSDR` 阻断 `wscript.exe` 拉起无窗 PowerShell。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 JScript 完整暴露外联 URL 与三项 ActiveX 组件，静态规则可直接落地命中，故纳入 SG。
- **落盘二进制精确校验**：`SHA-256 = 3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3cceaef4d3477401/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.js)

**实证复核摘要**：该样本为 3,750 字节明文 JScript，实测仅实现 ActiveX 执行上下文工厂与单条外联：从 hxxp://173[.]231[.]39[.]107/eminem/secured_stub[.]ps1 拉取 PowerShell 二级载荷至 C:\Temp\ 并重试 2 次，全程无密码框、网页登录框或覆盖层（has_pwd_input=false），应改判为静默投递器子赛道。原报告关于 PureLogsStealer 家族与 SWIFT 电汇诱饵的表述超出本地字节可证范围，仅能作为外部情报保留。脚本明文完整，SG/HSDR/3B-Agent 三层均具备可解性。

**本地磁盘实测证据锚点**：
- 实测 text_head 显示脚本构造 ActiveXObject 的 Scripting[.]FileSystemObject、WScript[.]Shell、MSXML2[.]XMLHTTP 三项执行上下文组件。
- 唯一外联为 hxxp://173[.]231[.]39[.]107/eminem/secured_stub[.]ps1，落盘目录为 C:\Temp\、重试 2 次。
- 文件实测 3,750 字节、SHA-256 3cceaef4…68a4 与落盘一致，has_pwd_input=false，无任何密码输入 UI。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的 PureLogsStealer 家族标注与 SWIFT 电汇单诱饵仅来自样本原名与外部情报，ground_truth 中无对应字节或文本可证，磁盘实样为 hash 命名。
- 原 MD 标题宣称的第 3 例大模型工程化注释等叙事性归因无法在本地字节中验证；实测脚本仅体现一级下载器功能，未见任何窃密模块。
<!-- CLAUDE_AUDIT_END -->
