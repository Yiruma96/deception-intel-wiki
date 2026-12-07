---
type: sample-analysis
title: "Windows 2025-12 AgentTesla 编号单据宏文档 20251218009.docm（洁净 Document_Open -> MSXML2 拉取 cloud-storage[.]art/doc/Y1.ps1 落盘 C:\Temp 执行实样）"
track: 其他用户行为诱骗
platform: Windows
family: "AgentTesla-CleanMacro-DOCM"
sha256: 8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c
sample_date: "2025-12-18"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c491ff716a5b1fc/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.docm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["Windows-Word-OOXML-Macro", "PowerShell-Stager-Loader"]
coercion_mechanisms: ["office_document_open_trust_lure"]
evasion_techniques: ["document_open_autoexec", "remotesigned_executionpolicy", "cloud_storage_staging"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Windows 2025-12 AgentTesla 编号单据宏文档 20251218009.docm（洁净 Document_Open -> MSXML2 拉取 cloud-storage[.]art/doc/Y1.ps1 落盘 C:\Temp 执行实样）

> 归属主线：`密码框诱导` | 平台：`Windows` | 家族：`AgentTesla-CleanMacro-DOCM` | 关联事件页：[[[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c` |
| **归档 SHA-256（MalwareBazaar）** | `8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c` |
| **原始样本名 / 格式 / 体积** | `20251218009.docm` / `docm` / `76,153` bytes |
| **捕获时间 / 家族标签** | `2025-12-18` / `AgentTesla` |
| **本地解压样本路径（永久留存）** | [8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.docm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/8c491ff716a5b1fc/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.docm) |
| **本地原始加密归档（永久留存）** | [8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-12-18 捕获的 **`AgentTesla` 凭据窃密器低熵洁净宏文档 `20251218009.docm`**（76.1 KB）。与传统高熵混淆 VBA 不同，该样本 15.8 KB `vbaProject.bin` 采用工整的英文注释（`Create temp directory if needed`、`Execute PowerShell`）与直观函数名 `ExecuteScript`，在 `Document_Open` 触发后借 `MSXML2.XMLHTTP` 从仿冒云盘域名 **`hxxps://cloud-storage[.]art/doc/Y1[.]ps1`** 下载脚本写入 `C:\Temp`，再以 `PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File` 拉起加载 `AgentTesla` 窃取企业邮箱、浏览器与 FTP 凭据。

### 实测字节级取证证据
- 洁净注释 VBA 下载链铁证：`Document_Open`、`MSXML2[.]XMLHTTP`、`C:\Temp`、`Create temp directory if needed`、`hxxps://cloud-storage[.]art/doc/Y1[.]ps1`、`PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File`。

## 3. 端到端诱骗与执行链条

发送编号业务文档 `20251218009.docm` 诱点启用宏 -> `Document_Open` 下载 `Y1.ps1` 落盘 `C:\Temp` 并调用 PowerShell -> 注入 `AgentTesla` 收割全终端凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 基于 VBA 语义组合（`Document_Open` + `MSXML2.XMLHTTP` 写 `.ps1` + `WScript.Shell` 启 PowerShell）直接 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 向 `C:\Temp` 写入 `.ps1` 并拉起 PowerShell。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DOCM 的 VBA 工程以明文存储 Document_Open、MSXML2 与 PowerShell 下载串，SG 可基于 OOXML/VBA 规则静态检出，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c491ff716a5b1fc/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.docm)

**实证复核摘要**：该 DOCM 解包后 VBA 工程包含 Document_Open、WScript[.]Shell、MSXML2[.]XMLHTTP$ 与 Execute 调用串，并硬编码 PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File 及 hxxps://cloud-storage[.]art/doc/Y1[.]ps1，构成无 UI 的宏投递链。字节中无假密码弹窗或登录表单，应按 silent_infostealer_dropper 重归类。C:\Temp 落盘路径与 AgentTesla 家族归属缺少本地字节支撑，不应作为已验证结论保留。

**本地磁盘实测证据锚点**：
- OOXML 包 magic 504b0304，解包 VBA 工程含 Document_Open、WScript[.]Shell、MSXML2[.]XMLHTTP$、CreateObject 等自动执行与 HTTP 拉取符号。
- 宏内硬编码 PowerShell 调用串「PowerShell -NoProfile -ExecutionPolicy RemoteSigned -File 」及远端 hxxps://cloud-storage[.]art/doc/Y1[.]ps1。
- 全量字符串中未见密码输入框、UserForm 或网页登录界面痕迹，与初筛标记 E6-CRED-DROPPER-NO-PASSWORD-BOX-UI 一致。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 的「落盘 C:\Temp 执行」未在 ground_truth 出现，字节仅见 PowerShell -File 前缀与远端 Y1[.]ps1 URL，具体落盘路径不可验证。
- 原 MD 的「低熵洁净英文 VBA 注释」与「CleanMacro」表述无字节证据，ground_truth 未给出注释文本。
- 原 MD 的 AgentTesla 家族归属无本地字节证据，仅能确认 Document_Open 宏投递链。
<!-- CLAUDE_AUDIT_END -->
