---
title: "UNC4057 APT 2026-11 欧洲政策简报 Euro50_Compact_Concept_Note_Revised_2026.pdf（首例 PDF 八进制转义 /URI 规避实样）"
type: sample_analysis
track: APT攻击
platform: Windows
family: "UNC4057"
sha256: 30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633
first_seen: "2026-11-16"
source_pool: live_malwarebazaar
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\30f70aff08c856d4\\30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.zip"
attack_surface: ["PDF-URI-lure", "spearphishing-attachment"]
coercion_mechanisms: ["policy-document-lure"]
evasion_techniques: ["octal-escaped-URI", "per-victim-tracking-token"]
solvable_layers: ["page-tagger", "3B-Agent"]
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密.md"
deception_subtype: apt_spearphish_chain
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# UNC4057 APT 2026-11 欧洲政策简报 Euro50_Compact_Concept_Note_Revised_2026.pdf（首例 PDF 八进制转义 /URI 规避实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633` |
| **原始交付文件名 / 归档** | `Euro50_Compact_Concept_Note_Revised_2026.pdf` |
| **归属家族 / 赛道** | `UNC4057` / **APT攻击**（`Windows`） |
| **首次捕获 / 归档日期** | `2026-11-16`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `519,279` 字节 |
| **本地落盘路径（永久留存）** | [30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/30f70aff08c856d4/30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.pdf) |
| **本地归档路径** | [30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.zip) |
| **父级事件档案** | [[[APT] APT28（Forest Blizzard）Operation RoundPress Webmail XSS静默窃密]] |

## 2. 核心发现摘要

2026-11-16 最新捕获的 **`UNC4057`** APT 欧洲宏观政策主题定向鱼叉 PDF `Euro50_Compact_Concept_Note_Revised_2026.pdf`（519 KB，标签 `HUN` 匈牙利/欧洲智库目标）。该样本展示了一种极隐蔽的 **PDF 语法级八进制转义 `/URI` 逃逸技术**：原始 PDF 将恶意链接编码为 `https\072\057\057swiftoak\056com\057colobus\13724e89e\057free...`（用八进制 `\072` 替代 `:`、`\057` 替代 `/`、`\056` 替代 `.`、`\137` 替代 `_`），导致所有直接正则匹配 `https://` 的传统邮件网关彻底漏扫，而 Adobe Acrobat/Chrome PDF 阅读器按 PDF 规范自动解码并跳转至带目标专属追踪令牌的 **`hxxps://swiftoak[.]com/colobus_24e89e/freestpewitsatoms[.]php?AT=cbjey723fvbnwl8fgrevhbnwa3dj28f4hkg`**！

## 3. 逆向与静态结构实证

- PDF 八进制转义绕过实证：原文字串含 `\072\057\057` 与 `\056` 规避明文 URL 提取，规范解码还原后完整暴露 `swiftoak[.]com/colobus_24e89e/freestpewitsatoms[.]php?AT=<35位追踪令牌>`。
- 519 KB 高保真政策文档伪装：瞄准欧洲财经智库与政府政策圈，以 `Euro50_Compact_Concept_Note_Revised_2026.pdf` 切入。

## 4. 完整诱导与攻击链还原

向欧洲政经智库投递 519 KB 修订版政策概念书 PDF -> 借八进制 `/URI` 绕过邮件网关 URL 检查 -> 收件人点击文档内参考/下载链接携带专属 `AT=` 令牌访问 `swiftoak[.]com` 触发定向钓鱼或载荷投递。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Windows-PDF-OctalURI-Evasion`, `APT-European-Policy-SpearPhishing`
- **诱导心理机制**：`euro50-policy-concept-note-lure`
- **对抗逃逸特征**：`pdf-octal-escaped-uri-obfuscation`, `519kb-official-styled-policy-pdf`, `per-victim-tracking-token-at-param`
- **分层落地判定**：`SG` 的 PDF 解析器必须严格执行 PDF 字符串八进制（`\ddd`）与十六进制（`<...>`）反序列化后再做 `/URI` 审查，并将“常规 HTTP URL 刻意对 `://.` 进行八进制转义”直接判为高危对抗信号；`page-tagger` 与 `3B-Agent` 在浏览器打开落地页时实时兜底。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — 全文无任何 UI 密码框、无 has_pwd_input、ui_pwd_hits 为空，仅含恶意超链接与诱饵正文，不具备 SG 层可判定对象，故 SG 不成立
- **落盘二进制精确校验**：`SHA-256 = 30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/30f70aff08c856d4/30f70aff08c856d470933a9d1f0d8387723ebd7141c0131e85808ba22ed7e633.pdf)

**实证复核摘要**：该样本为 UNC4057 的欧洲政策简报主题 PDF 鱼叉诱饵，6 页正文无任何密码输入界面，欺骗面完全由超链接跳转承载；/URI 经八进制转义规避基于明文字符串的 URL 提取。静态可深度核查（明文 PDF 结构，未触及不透明二进制边界），但 SG 层不适用，应按 page-tagger/3B-Agent 层重新界定可解layer并补录 parent_event。

**本地磁盘实测证据锚点**：
- PDF 1.4 文档内 /Annot /Subtype /Link 的 /URI 全部采用八进制转义编码，解码后指向 hxxps://swiftoak[.]com/colobus_13724e89e/freestpewitsatoms[.]php?AT=cbjey723fvbnwl8fgrevhbnwa3dj28f4hkg，末尾 AT 参数为逐受害者追踪令牌
- 样本 SHA-256 与 MD 声明一致，printable_ratio 0.801、6 页 Microsoft Word 2016 生成，属明文可解析文档而非不透明二进制

**自查纠偏记录（较旧版报告修正项）**：
- MD 的 solvable_layers 标注含 SG，但 ground_truth 中 ui_pwd_hits 为空且 has_pwd_input 为 false，无任何密码输入诱导面，SG 层应剔除
- ground_truth.urls 为空数组，而 /URI 字段实际以八进制转义（\072\057\057 等）编码，URL 提取器未能识别，导致 urls 与字节事实不一致
<!-- CLAUDE_AUDIT_END -->
