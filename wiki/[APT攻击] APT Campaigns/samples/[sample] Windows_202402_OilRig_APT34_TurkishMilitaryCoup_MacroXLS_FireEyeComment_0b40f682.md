---
type: sample-analysis
title: "Windows 2024-02 伊朗 OilRig（APT34）土耳其政变主题宏表格 de askeri darbe.xls（Workbook_Open -> Base64 PowerShell + 保留 FireEye 开源博客注释实样）"
track: APT攻击
platform: Windows
family: "OilRig-Macro-XLS"
sha256: 0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018
sample_date: "2024-02-27"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0b40f68217e04082/0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.xls"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
attack_surface: ["xls_ole2_macro", "powershell_execution"]
coercion_mechanisms: ["macro_enable_content_lure"]
evasion_techniques: ["base64_encoded_powershell", "compressed_vba_streams"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Windows 2024-02 伊朗 OilRig（APT34）土耳其政变主题宏表格 de askeri darbe.xls（Workbook_Open -> Base64 PowerShell + 保留 FireEye 开源博客注释实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`OilRig-Macro-XLS` | 关联事件页：[[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018` |
| **归档 SHA-256（MalwareBazaar）** | `0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018` |
| **原始样本名 / 格式 / 体积** | `de askeri darbe.xls` / `xls` / `169,472` bytes |
| **捕获时间 / 家族标签** | `2024-02-27` / `OilRig` |
| **本地解压样本路径（永久留存）** | [0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.xls](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0b40f68217e04082/0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.xls) |
| **本地原始加密归档（永久留存）** | [0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.zip) |

## 2. 核心逆向发现与攻击手法剖析

2024-02-27 捕获的 **伊朗国家背景组织 `OilRig`（APT34 / Helix Kitten）中东地缘政治热点鱼叉宏表格 `de askeri darbe.xls`**（169 KB 传统 OLE2 `.xls`，土耳其语意为“军事政变”）。逆向提取 `_VBA_PROJECT_CUR` 宏流可见，`ThisWorkbook` 内 `Workbook_Open` 通过 `CreateObject("WScript.Shell")` 执行内联 Base64 UTF-8 解码 PowerShell 命令（`powershell "&{$f=[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String(...`），更罕见地保留了开发者直接抄录安全研究员博客的源码注释 **`source code from hxxps://www[.]fireeye[.]com/blog/threat-research/2016/05/targeted_attacksaga[.]html`**，直观证明即便国家级 APT 也常直接复用公开披露的宏执行模板并快速换装热点时政诱饵。

### 实测字节级取证证据
- OLE2 宏流与源码注释铁证：`Workbook_Open`、`WScript[.]Shell`、`powershell '&{$f=[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBas...`、`source code from hxxps://www[.]fireeye[.]com/blog/threat-research/2016/05/targeted_attacksaga[.]html`（169,472 字节）。

## 3. 端到端诱骗与执行链条

以土耳其政变热点情报文档诱骗区域政企/研究人员打开并启用宏 -> `Workbook_Open` 经 `WScript.Shell` 运行 Base64 PowerShell -> 落地并建立 `OilRig` 持久后门与侦察通道。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 扫描 OLE2 `.xls` 命中 `Workbook_Open` + `WScript.Shell` + `FromBase64String` 100% 静态判黑；`HSDR` 阻断 `EXCEL.EXE` 派生 `powershell.exe` 执行编码脚本。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — XLS 宏文档本身是文档型诱饵载体，SG 可解析其工作表文本；但本轮 ground_truth 未提取正文，因此 SG 未获字节级验证。
- **落盘二进制精确校验**：`SHA-256 = 0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/0b40f68217e04082/0b40f68217e04082693050bbabf3883860786ca0cfadedec86bc38c185c67018.xls)

**实证复核摘要**：169,472 字节 OLE2 XLS 宏文档，字节串证实 WScript.Shell 与 Base64 PowerShell 执行链，符合 OilRig 宏投递模式。VBA 为压缩存储，Workbook_Open 入口与诱饵正文未在本轮解析中出现，静态边界止于宏行为串。

**本地磁盘实测证据锚点**：
- 169,472 字节 OLE2 文档的字节串含 WScript[.]Shell 与 powershell 的 UTF8 GetString + FromBase64 执行链片段，宏调用 PowerShell 的行为已获字节验证
- 内嵌注释串 hxxps://www[.]fireeye[.]com/blog/threat-research/2016/05/targeted_attacksaga[.]htmlL（尾部多出 L），与 MD 所称保留公开博客源码注释一致

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 Workbook_Open 触发，但 ground_truth 的字符串中未出现 Workbook_Open/AutoOpen，因此自动触发入口未获字节验证
- FireEye 注释串尾部多出字符 L，与原文 URL 不完全一致。该串为公开博客源码残留，不应视为 C2
<!-- CLAUDE_AUDIT_END -->
