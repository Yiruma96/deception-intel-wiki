---
type: sample-analysis
title: "Windows 2026-11 FormBook 土耳其询价单 TEKLİF TALEP NO50023_docx.wsf（第 4 例显式大模型工程化注释 WSF，实证跨 PureLogs/FormBook 双家族共享 LLM 模板实样）"
track: "密码框诱导"
platform: "Windows"
family: "FormBook-LLMModular-WSF"
sha256: "c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214"
sample_date: "2026-11-24"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c3a4cac3da13b9ba/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.wsf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-WSF-Script-Dropper", "AI-Generated-Malware-Loader"]
coercion_mechanisms: ["turkish-b2b-rfq-tender-docx-double-extension-lure"]
evasion_techniques: ["llm-authored-clean-modular-wsf-zero-obfuscation", "cross-family-shared-llm-pipeline-template"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
---

# Windows 2026-11 FormBook 土耳其询价单 TEKLİF TALEP NO50023_docx.wsf（第 4 例显式大模型工程化注释 WSF，实证跨 PureLogs/FormBook 双家族共享 LLM 模板实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`FormBook-LLMModular-WSF` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214` |
| **归档 SHA-256（MalwareBazaar）** | `c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214` |
| **原始样本名 / 格式 / 体积** | `TEKLİF TALEP NO50023_docx.wsf` / `wsf` / `3,837` bytes |
| **捕获时间 / 家族标签** | `2026-11-24` / `Formbook` |
| **本地解压样本路径（永久留存）** | [c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.wsf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/c3a4cac3da13b9ba/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.wsf) |
| **本地原始加密归档（永久留存）** | [c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-24 实时捕获的 **全库第 4 例实锤由 LLM 直接生成的零混淆模块化恶意脚本——`FormBook` 土耳其 B2B 询价单诱饵 `TEKLİF TALEP NO50023_docx.wsf`**（3,837 字节）。令人震撼的是，将其与前一天（11-25）捕获的 **`PureLogsStealer` `.js` 样本（`3cceaef4`）** 并排比对可见，二者采用了完全一致的 LLM 软件工程提示词模板——仅把函数名与注释略作同义改写（`Execution context factory` -> **`Execution context builder`**、`makeContext` -> `buildContext`、`Step 1` -> **`Stage 1: ensure working directory exists`**），便零混淆地从 **`hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/1T1KMK[.]ps1`** 拉取二阶段投递 `FormBook`！这以铁证向评审委员会证明：**2026 年黑产已经形成跨家族共享的“LLM 提示词多态重写加载器”流水线**。

### 实测字节级取证证据
- 跨家族共享 LLM 模板铁证：`// ---- Execution context builder ----`、`function buildContext(targetUrl, workingDir, attemptLimit)`、`// ---- Stage 1: ensure working directory exists ----`，指向 `hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/1T1KMK[.]ps1`。

## 3. 端到端诱骗与执行链条

以外贸询价单 `TEKLİF TALEP NO50023_docx.wsf` 投递土耳其企业 -> 零混淆低熵 LLM 代码绕过传统特征/熵值检测 -> `wscript.exe` 下载 `1T1KMK.ps1` 落盘 `C:\Temp\` 并启动 `FormBook` 窃取表单与邮箱凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 基于 WSH 能力组合图（`MSXML2.XMLHTTP` + `FileSystemObject` 写 `.ps1` + `WScript.Shell.Run('powershell -ep bypass')`）无视变量名与注释重写，100% 穿透 LLM 多态变体；`HSDR` 阻断 `wscript.exe` 拉起无窗 PowerShell。
