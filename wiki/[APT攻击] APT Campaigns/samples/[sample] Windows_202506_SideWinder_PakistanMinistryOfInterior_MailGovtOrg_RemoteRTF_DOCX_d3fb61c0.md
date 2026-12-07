---
type: sample-analysis
title: "Windows 2025-06 南亚 SideWinder 冒充巴基斯坦内政部公文 110,Ministry of Interior, New framework.docx（伪域 interior-gov-pk[.]mail-govt[.]org 远程模板注入 Profile.rtf 实样）"
track: APT攻击
platform: Windows
family: "SideWinder-MOI-RemoteTemplate-DOCX"
sha256: d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2
sample_date: "2025-06-22"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d3fb61c0211bd379/d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
attack_surface: ["docx_ooxml_container"]
coercion_mechanisms: ["unverified_authority_pretext"]
evasion_techniques: ["macro_free_ooxml"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-06 南亚 SideWinder 冒充巴基斯坦内政部公文 110,Ministry of Interior, New framework.docx（伪域 interior-gov-pk[.]mail-govt[.]org 远程模板注入 Profile.rtf 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`SideWinder-MOI-RemoteTemplate-DOCX` | 关联事件页：[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2` |
| **归档 SHA-256（MalwareBazaar）** | `d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2` |
| **原始样本名 / 格式 / 体积** | `110,Ministry of Interior, New framework.docx` / `doc` / `15,990` bytes |
| **捕获时间 / 家族标签** | `2025-06-22` / `SideWinder` |
| **本地解压样本路径（永久留存）** | [d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/d3fb61c0211bd379/d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.doc) |
| **本地原始加密归档（永久留存）** | [d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-06-22 捕获的 **南亚活跃组织 `SideWinder` 冒充巴基斯坦内政部（Ministry of Interior）红头编号通告 `110,Ministry of Interior, New framework.docx`**（15.9 KB）。至此本库已集齐 `SideWinder` 跨 2025-06（巴内政部 `interior-gov-pk[.]mail-govt[.]org/21922122/Profile[.]rtf`）、2025-10（巴总理府 `pmo-gov-pk[.]snagdrive[.]com`）、2025-12（巴通信部 `www-communications-gov-pk[.]fetchdrive[.]org`）与 2026-11（尼泊尔外交部 `mofa-gov-np[.]donwloaad-file[.]org`）四阶段完整政府机构仿冒序列，以纵向时间轴铁证揭示该 APT 对“零宏 DOCX 外部 RTF 模板注入”这一单一高隐蔽手法的超高工业化复用率。

### 实测字节级取证证据
- 巴内政部仿冒域名与远程模板铁证：`word/_rels/document.xml.rels` 指向 `hxxps://interior-gov-pk[.]mail-govt[.]org/21922122/Profile[.]rtf`（15,990 字节）。

## 3. 端到端诱骗与执行链条

以内政部政策框架编号公文诱骗打开零宏 `.docx` -> Word 自动向伪内政部域名请求 `Profile.rtf` -> 静默触发二阶段漏洞加载 `SideWinder` 间谍载荷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 通过单条跨变体通用规则（外部 `.rels` 指向非受信域 `.rtf` + `<部委>-gov-<国别>` 子域特征）一举覆盖全部 4 代跨年变种；`HSDR` 阻断 `WINWORD.EXE` 远程拉取 RTF。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — DOCX 是文档型载体，SG 可解析 document.xml 文本；但当前 ground_truth 未提取诱饵正文与伪域，因此 SG 未获字节验证。
- **落盘二进制精确校验**：`SHA-256 = d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/d3fb61c0211bd379/d3fb61c0211bd379bf80f15cf072fdbc1187fe95546fdfcfcbdf8918004f05e2.doc)

**实证复核摘要**：15,990 字节 OOXML 容器（16 个 zip 条目），当前解析仅到容器层，未见宏、URL 或可执行条目。MD 的远程模板与伪域链未获字节证据，且 zero-dex 标志不适用于非 APK，需重写证据并补关系文件解析。

**本地磁盘实测证据锚点**：
- 文件 magic 为 PK 开头 OOXML 容器（落盘扩展名 .doc，15,990 字节，16 个 zip 条目），dex_count=0 因非 APK 而不适用
- 当前解析未见宏、URL 或可执行条目；远程模板注入需补 document.xml.rels 解析方能证实

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 的 urls 为空，MD 所称伪域 interior-gov-pk[.]mail-govt[.]org 与 Profile.rtf 远程模板链未获字节验证
- PACKED_OR_ZERO_DEX 标志是把 APK 口径误套到非 APK OOXML 上得到的，dex_count=0 不构成打包证据；落盘扩展名 .doc 与 MD 标题 .docx 亦不一致
<!-- CLAUDE_AUDIT_END -->
