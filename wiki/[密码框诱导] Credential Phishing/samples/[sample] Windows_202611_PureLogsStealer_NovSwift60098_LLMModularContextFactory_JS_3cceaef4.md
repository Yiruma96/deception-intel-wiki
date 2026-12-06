---
type: sample-analysis
title: "Windows 2026-11 PureLogsStealer 银行电汇单 NovSwift60098.js（第 3 例显式大模型工程化注释 JS：Execution context factory + Step 1–3 拉取 secured_stub.ps1 实样）"
track: "密码框诱导"
platform: "Windows"
family: "PureLogsStealer-LLMModular-JS"
sha256: "3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4"
sample_date: "2026-11-25"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3cceaef4d3477401/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.js"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3cceaef4d347740193644be82ab5c870b1e81a9f08f53540afff0c8a45df68a4.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSH-JScript-Dropper", "AI-Generated-Malware-Loader"]
coercion_mechanisms: ["swift-wire-transfer-advice-finance-lure"]
evasion_techniques: ["llm-authored-clean-modular-js-zero-obfuscation", "random-base36-temp-ps1-execution"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
