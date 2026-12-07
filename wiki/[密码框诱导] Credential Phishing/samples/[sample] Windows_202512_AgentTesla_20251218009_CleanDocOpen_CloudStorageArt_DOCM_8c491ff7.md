---
type: sample-analysis
title: "Windows 2025-12 AgentTesla 编号单据宏文档 20251218009.docm（洁净 Document_Open -> MSXML2 拉取 cloud-storage[.]art/doc/Y1.ps1 落盘 C:\Temp 执行实样）"
track: "密码框诱导"
platform: "Windows"
family: "AgentTesla-CleanMacro-DOCM"
sha256: "8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c"
sample_date: "2025-12-18"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c491ff716a5b1fc/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.docm"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8c491ff716a5b1fca672bc23db6308d080bc3aba37f7b217364f7e1a2b9e8d7c.zip"
parent_page: "[事件] FormBook与macOS_XLoader跨平台假对账单与签名办公镜像窃密链.md"
attack_surface: ["Windows-Word-OOXML-Macro", "Windows-Credential-Stealer"]
coercion_mechanisms: ["numbered-commercial-document-macro-enable-lure"]
evasion_techniques: ["low-entropy-clean-english-vba-comments", "remotesigned-executionpolicy-ps1-drop"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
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
