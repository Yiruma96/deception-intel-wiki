---
type: sample-analysis
title: "Windows 2025-12 南亚 SideWinder 冒充巴基斯坦联邦通信部新省划设简报 Brief National Initiative for New Provinces.docx（伪域 www-communications-gov-pk[.]fetchdrive[.]org 远程注入实样）"
track: APT攻击
platform: Windows
family: "SideWinder-RemoteTemplate-DOCX"
sha256: 30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b
sample_date: "2025-12-11"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/30be03d9709a15d6/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.doc"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
attack_surface: ["windows-ooxml-document", "remote-template-injection"]
coercion_mechanisms: ["fake-ministry-policy-brief", "authority-impersonation"]
evasion_techniques: ["zero-macro-template-injection", "zip-ooxml-container"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链.md"
deception_subtype: office_macro_or_template
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Windows 2025-12 南亚 SideWinder 冒充巴基斯坦联邦通信部新省划设简报 Brief National Initiative for New Provinces.docx（伪域 www-communications-gov-pk[.]fetchdrive[.]org 远程注入实样）

> 归属主线：`APT攻击` | 平台：`Windows` | 家族：`SideWinder-RemoteTemplate-DOCX` | 关联事件页：[[[APT] SideWinder 南亚海事国防与核能DOCX远程模板注入RTF漏洞链]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b` |
| **归档 SHA-256（MalwareBazaar）** | `30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b` |
| **原始样本名 / 格式 / 体积** | `Brief National Initiative for New Provinces.docx` / `doc` / `15,933` bytes |
| **捕获时间 / 家族标签** | `2025-12-11` / `SideWinder` |
| **本地解压样本路径（永久留存）** | [30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.doc](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/30be03d9709a15d6/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.doc) |
| **本地原始加密归档（永久留存）** | [30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.zip) |

## 2. 核心逆向发现与攻击手法剖析

2025-12-11 捕获的 **南亚活跃组织 `SideWinder` 精准针对巴基斯坦中央部委的政策简报诱饵 `Brief National Initiative for New Provinces.docx`**（15.9 KB，与第 49 波 2026-11 伊朗旅行通告 `07213fea` 形成跨年度持续武器化对照）。文档正文极为考究，冒充“巴基斯坦联邦通信部长办公室（`Office of the Federal Minister for Communications, Government of Pakistan`）”起草的新省行政区划改革政策简报，完全不含任何 VBA 宏，却在 `word/_rels/document.xml.rels` 中隐藏了指向 **`hxxps://www-communications-gov-pk[.]fetchdrive[.]org/17726/1/2573/2/32/0/0/m/files-f1f41bb3/Fontlayer[.]rtf`** 的外部模板注入链接（子域完美仿冒巴通信部官网 `www.communications.gov.pk`），打开瞬间静默拉取 `Fontlayer.rtf` 触发漏洞链！

### 实测字节级取证证据
- 巴基斯坦部委政策诱饵与远程模板铁证：`word/document.xml` 载有 `Proposed Formation of New Provinces — Office of the Federal Minister for Communications Government of Pakistan`，`document.xml.rels` 指向 `hxxps://www-communications-gov-pk[.]fetchdrive[.]org/17726/1/2573/2/32/0/0/m/files-f1f41bb3/Fontlayer[.]rtf`。

## 3. 端到端诱骗与执行链条

向巴基斯坦政界与公务员定向投递零宏政策简报 `.docx` -> 绕过宏禁用策略 -> Word 自动请求伪巴通信部域名拉取远程 `Fontlayer.rtf` -> 静默执行 `SideWinder` 窃密载荷。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, HSDR, 3B-Agent`
- **分层检出与防御落地**：`SG` 校验 `.docx` 全部 `.rels` 中的外部模板 URI，凡含多段短横线仿冒 `.gov` 子域且拉取 `.rtf` 100% 静态判黑；`HSDR` 阻断 `WINWORD.EXE` 自动拉取并执行陌生域名远程 RTF。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`office_macro_or_template`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 含 SG：OOXML 关系文件可静态判定远程模板外链，具备 SG 介入条件，但本批未提取到 URL。
- **落盘二进制精确校验**：`SHA-256 = 30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/30be03d9709a15d6/30be03d9709a15d677b7692855993f1ef3708d568c27c293cc2f02295ce99c4b.doc)

**实证复核摘要**：该样本为 PK 魔数 OOXML 文档容器（18 条目、零 dex），与 SideWinder 零宏远程模板注入载体形态相符；但关键伪域 URL 未在实测中复现，且扩展名与魔数不符。静态深度仅达容器与元数据层。

**本地磁盘实测证据锚点**：
- SHA-256 实测一致，容器为 PK/OOXML，18 个条目、dex_count=0、packer_hits 为空。
- ground_truth 的 urls 为空，MD 所述 www-communications-gov-pk[.]fetchdrive[.]org 未在静态字节中检出。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标注扩展名 .doc，但实测魔数为 504b0304（PK/OOXML zip），文件类型标注不符
- MD 标题所述伪域 www-communications-gov-pk[.]fetchdrive[.]org 在 ground_truth 的 urls 中为空，未静态复现
<!-- CLAUDE_AUDIT_END -->
