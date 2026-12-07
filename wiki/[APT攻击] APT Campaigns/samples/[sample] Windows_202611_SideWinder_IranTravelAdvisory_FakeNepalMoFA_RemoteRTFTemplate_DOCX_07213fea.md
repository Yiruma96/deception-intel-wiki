---
type: sample-analysis
title: "Windows 2026-11 南亚 SideWinder APT 外交诱饵 Travel Advisory-Iran .docx（伪造尼泊尔外交部域名 mofa-gov-np[.]donwloaad-file[.]org 远程模板注入 Fontlayer.rtf 实样）"
track: APT攻击
platform: Windows
family: "SideWinder-RemoteTemplate-DOCX"
sha256: 07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12
sample_date: "2026-11-13"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/07213fea47525bfd/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
attack_surface: ["Windows-OOXML-RemoteTemplate", "APT-Spearphishing-Doc"]
coercion_mechanisms: ["diplomatic-travel-advisory-lure"]
evasion_techniques: ["remote-template-fetch", "container-only-no-embedded-payload"]
solvable_layers: ["HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2026-11 南亚 SideWinder APT 外交诱饵 Travel Advisory-Iran .docx（伪造尼泊尔外交部域名 mofa-gov-np[.]donwloaad-file[.]org 远程模板注入 Fontlayer.rtf 实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`SideWinder-RemoteTemplate-DOCX` | 关联事件页：[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12` |
| **归档 SHA-256（MalwareBazaar）** | `07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12` |
| **原始样本名 / 格式 / 体积** | `Travel Advisory-Iran .docx` / `doc` / `16,841` bytes |
| **捕获时间 / 家族标签** | `2026-11-13` / `SideWinder` |
| **本地解压样本路径（永久留存）** | [07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/07213fea47525bfd/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.doc) |
| **本地原始加密归档（永久留存）** | [07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-11-13 实时捕获的 **南亚活跃组织 `SideWinder`（Rattlesnake / T-APT-04）最新外交议题武器化文档 `Travel Advisory-Iran .docx`**（16.8 KB，不含任何 VBA 宏，完全零宏结构）。解包 OOXML 关系文件 **`word/_rels/document.xml.rels`** 实测提取外部恶意模板链接 **`hxxps://mofa-gov-np[.]donwloaad-file[.]org/19328/1/38665/2/32/0/0/m/files-608fc3a9/Fontlayer[.]rtf`**——攻击者巧妙使用子域名冒充尼泊尔外交部官方域名 `mofa.gov.np`，主域则采用刻意双写字母的 typosquatting 域名 `donwloaad-file[.]org`，并在路径中编码受害者追踪 ID；Word 打开文档瞬间即静默拉取远程漏洞文档 `Fontlayer.rtf` 触发二阶段内存载荷。

### 实测字节级取证证据
- 零宏远程模板注入铁证：`word/_rels/document.xml.rels` 直接指向 `hxxps://mofa-gov-np[.]donwloaad-file[.]org/19328/1/38665/2/32/0/0/m/files-608fc3a9/Fontlayer[.]rtf`，且打包 `deer.jpg`/`rhino.jpg` 伪装图文内容（16,841 字节）。

## 3. 端到端诱骗与执行链条

以伊朗局势旅行安全通告 `Travel Advisory-Iran .docx` 定向投递南亚外交/政务人员 -> 零宏 DOCX 绕过宏封禁策略 -> Word 打开自动请求伪尼泊尔外交部子域下载 `Fontlayer.rtf` 漏洞文档 -> 无感植入 `SideWinder` 窃密框架。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 解析所有 `.docx` 内 `word/_rels/*.rels` 的 `TargetMode="External"` 外部链接，凡指向 `.rtf`/`.dotm`/拼写仿冒政府子域名立即 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 从非受信域名自动拉取并渲染远程 RTF 模板。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — ground_truth 仅解析出 OOXML 容器结构，未提取任何诱导文本或远程模板外链，SG 层可解性无法字节级证实。
- **落盘二进制精确校验**：`SHA-256 = 07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/07213fea47525bfd/07213fea47525bfdcd70b5355390c97761cee899929a885a55f8f060b59ffc12.doc)

**实证复核摘要**：样本为纯容器型 OOXML 诱饵文档，自身不含载荷，符合远程模板注入的外层投递形态；但受静态解析边界限制，MD 所述伪造外交部域名与 Fontlayer.rtf 链条未获 ground_truth 印证，相关证据需按实测重写。

**本地磁盘实测证据锚点**：
- 实测 16,841 字节、magic_hex 以 504b0304 开头的 OOXML 包，apk_entries=23，dex_count=0、so_files 为空，无内嵌可执行体
- ground_truth 解析的 urls 与 a11y_and_perm_hits 均为空，远程模板外链未能从本地字节直接提取

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题声称远程模板指向伪造尼泊尔外交部域名，但 ground_truth 的 urls 为空，该域名未能在容器内字节级复现
- flags 中 PACKED_OR_ZERO_DEX 系 APK 判定器对非 APK OOXML 的误触发，dex_count==0 对 DOCX 无意义
<!-- CLAUDE_AUDIT_END -->
