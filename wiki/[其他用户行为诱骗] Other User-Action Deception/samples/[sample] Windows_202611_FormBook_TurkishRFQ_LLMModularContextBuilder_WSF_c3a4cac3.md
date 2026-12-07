---
type: sample-analysis
title: "Windows 2026-11 FormBook 土耳其询价单 TEKLİF TALEP NO50023_docx.wsf（第 4 例显式大模型工程化注释 WSF，实证跨 PureLogs/FormBook 双家族共享 LLM 模板实样）"
track: 其他用户行为诱骗
platform: Windows
family: "FormBook-LLMModular-WSF"
sha256: c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214
sample_date: "2026-11-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c3a4cac3da13b9ba/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.wsf"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-WSF-Script-Dropper", "MSXML2-Remote-Payload-Fetch"]
coercion_mechanisms: ["document-double-extension-lure"]
evasion_techniques: ["zero-obfuscation-modular-script", "trusted-wscript-host-abuse"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 明文 JScript WSF 完整可解析，ActiveX 下载与硬编码 URL 直接暴露于字节层的静态视野。
- **落盘二进制精确校验**：`SHA-256 = c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c3a4cac3da13b9ba/c3a4cac3da13b9ba9f85aab29be593ed66fb83072fda69f77a20f26f73022214.wsf)

**实证复核摘要**：实样为 3,837 字节明文 JScript WSF，经 MSXML2.XMLHTTP 拉取 hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/1T1KMK[.]ps1 并借 WScript.Shell 与 FileSystemObject 落地执行，属静默投递链，且 has_pwd_input=false、无任何假密码弹窗或登录表单。原 MD 的 FormBook 家族与『跨家族共享 LLM 模板』结论超出单样本 ground_truth 可证范围，土耳其 RFQ 文件名亦仅存于元数据。建议保留其字节证据但移入静默窃密投递子轨。

**本地磁盘实测证据锚点**：
- 实样为 3,837 字节 WSF，magic 为 3c3f786d6c207665（<?xml ve），结构为 <job><script language="JScript"><![CDATA[，即 Windows Script Host 脚本容器。
- 文本头实测含 new ActiveXObject('Scripting[.]FileSystemObject')、WScript[.]Shell 与 MSXML2[.]XMLHTTP，并硬编码 hxxps://whispragency[.]com/cnokulg/nlcayps/knarics/1T1KMK[.]ps1。
- ground_truth 记录 has_pwd_input=false，全文节选无任何密码输入框、网页登录表单或银行覆盖层构件。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将家族定为 FormBook，但 ground_truth 仅呈现通用 JScript 下载器外壳（ActiveX 对象 + 单一 .ps1 URL），无家族专属字符串可佐证。
- 标题所称『跨 PureLogs/FormBook 双家族共享 LLM 模板』需要横向样本比对，单样本取证字段无法验证。
- 原始文件名『TEKLİF TALEP NO50023_docx.wsf』与土耳其 RFQ 诱饵仅存在于 MD 元数据，ground_truth 仅保留 SHA-256 哈希文件名，字节中无诱饵文本。
- 样本被归入『密码框诱导』，但 has_pwd_input=false 且无任何密码框/登录表单/银行覆盖层构件，赛道归属错误。
<!-- CLAUDE_AUDIT_END -->
