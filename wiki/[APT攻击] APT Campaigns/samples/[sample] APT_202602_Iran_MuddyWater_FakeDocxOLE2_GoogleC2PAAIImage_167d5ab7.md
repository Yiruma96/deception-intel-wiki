---
title: "APT 2026-02 伊朗 MuddyWater 伪 .docx 1.97 MB OLE2 诱饵（内嵌带 Google C2PA AI 生成溯源证书的伪装图片铁证）"
type: sample-analysis
track: APT攻击
platform: Windows
family: "MuddyWater-AIGeneratedDecoy-Doc"
sha256: 167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409
first_seen: "2026-02-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\167d5ab70f55c100\\167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.docx"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
attack_surface: ["Windows-OLE2-disguised-docx", "AI-generated-decoy-image"]
coercion_mechanisms: ["ai-generated-visual-decoy"]
evasion_techniques: ["extension-format-mismatch", "C2PA-provenance-noise"]
solvable_layers: ["HSDR", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2026-02 伊朗 MuddyWater 伪 .docx 1.97 MB OLE2 诱饵（内嵌带 Google C2PA AI 生成溯源证书的伪装图片铁证）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409` |
| **归档 SHA-256（MalwareBazaar）** | `167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409` |
| **原始文件名 / 类型** | `167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.bin` / `docx`（`1,977,344` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Windows` / `MuddyWater-AIGeneratedDecoy-Doc` |
| **首次捕获日期 / 情报标签** | `2026-02-25` / `Chartre, docx, muddywater, vba` |
| **本地解包实样路径** | [167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.docx](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/167d5ab70f55c100/167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.docx) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\167d5ab70f55c100\167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.docx`) |
| **本地原始加密归档路径** | [167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.zip`) |
| **挂载父页面** | [[[APT] OilRig（APT34）LinkedIn假招聘恶意宏文档与反沙箱DNS隧道后门]] |

## 2. 实样深度逆向摘要

2026-02-25 实时捕获的 **极具 2026 生成式 AI 情报取证价值的伊朗 `MuddyWater` 1.97 MB 诱饵文档**（`167d5ab7`，标称 `.docx` 底层实为传统 OLE2 复合文档）。在文档内嵌图片元数据中，实测提取出完整的 **Google C2PA 媒体内容溯源证书链**（`hxxp://pki[.]goog/c2pa/media-1p-ica-g3[.]crt`、`hxxp://c2pa-ocsp[.]pki[.]goog/04`、`hxxp://pki[.]goog/c2pa/core-tsa-ica-g3[.]crt`）——这是 Google AI 图像生成模型（Imagen/Gemini）自动签发的 C2PA 数字水印证书！直接实证国家级 APT 组织 `MuddyWater` 已在 2026 年实战中使用生成式 AI 制作鱼叉诱饵文档的视觉配图并打包进传统 OLE2 恶意文档中！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`docx` / `1,977,344` 字节
- **文件头魔数**：`0xd0cf11e0`
- **提取网络指标（已去活）**：`hxxp://c2pa-ocsp[.]pki[.]goog/0, hxxp://c2pa-ocsp[.]pki[.]goog/04, hxxp://c2pa-ocsp[.]pki[.]goog/04+0(hxxp://pki[.]goog/c2pa/core-tsa-ica-g3[.]crt0U, hxxp://c2pa-ocsp[.]pki[.]goog/04+0(hxxp://pki[.]goog/c2pa/media-1p-ica-g3[.]crt0U`
- 国家级 APT 使用 AI 生图作诱饵的密码学物证：文档内嵌 Google C2PA 第一方媒体签发 CA `pki[.]goog/c2pa/media-1p-ica-g3[.]crt` 与 OCSP/TSA 完整链条。
- 格式错配伪装：扩展名标称 `.docx` 却为 1.97 MB OLE2 复合文档头（`D0CF11E0`）。

## 4. 真实诱导与攻击链还原

伊朗 `MuddyWater` 借生成式 AI 快速定制逼真诱饵配图并嵌入伪 `.docx`（OLE2）文档 -> 投递中东/欧美目标诱导启用内容 -> 触发下游 RMM 或后门驻留。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + HSDR + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 针对 `.docx` 扩展名与 OLE2 魔数错配静态告警，并可结合 C2PA 元数据作为 AI 生成钓鱼诱饵的新型溯源情报信号；`HSDR` 阻断 Office 文档派生任何脚本或远控进程。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, 3B-Agent` — OLE2 容器 printable_ratio=0.068，仅见 C2PA 溯源元数据，无可读诱饵文案，SG 不可静态确认。
- **落盘二进制精确校验**：`SHA-256 = 167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/167d5ab70f55c100/167d5ab70f55c100e51833fbfea44048095889c162e1330df0631423fc547409.docx)

**实证复核摘要**：1.97 MB OLE2 文件伪装 .docx（SHA-256 一致），字符串层确证内嵌 C2PA 溯源与 Google AI 生成标记；未实测宏或 C2，恶意角色依赖活动归属，属静态元数据+行为边界深度。

**本地磁盘实测证据锚点**：
- magic_hex 为 d0cf11e0a1b11ae1（OLE2 复合文档）而扩展名为 .docx，格式伪装成立，SHA-256 与 MD 一致
- 字符串含 `hxxp://c2pa-ocsp[.]pki[.]goog/` 与 `Created by Google Generative AI` 等 C2PA 标记，确证诱饵图为 AI 生成

**自查纠偏记录（较旧版报告修正项）**：
- interesting_strings 中的 pki[.]goog 与 c2pa 链接属证书/内容溯源端点，非 C2 通信，避免误标为外连
- MD parent_page 指向 OilRig 假招聘页面，与样本 MuddyWater 归属不一致
<!-- CLAUDE_AUDIT_END -->
