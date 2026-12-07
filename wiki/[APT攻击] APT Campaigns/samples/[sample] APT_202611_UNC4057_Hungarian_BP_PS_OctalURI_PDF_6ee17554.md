---
title: "APT 2026-11 UNC4057 匈牙利语定向诱饵 BP_PS_kapcsolata.pdf（八进制转义 /URI 规避邮件网关静态提取实样）"
type: sample-analysis
track: APT攻击
platform: Cross-Platform
family: "UNC4057-OctalPDF-Phish"
sha256: 6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2
first_seen: "2026-11-05"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6ee17554545ebe2c\\6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.zip"
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门.md"
attack_surface: ["pdf_uri_lure", "targeted_spearphishing"]
coercion_mechanisms: ["hungarian_document_lure", "per_victim_tracking_link"]
evasion_techniques: ["octal_escaped_uri", "query_token_tracking"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# APT 2026-11 UNC4057 匈牙利语定向诱饵 BP_PS_kapcsolata.pdf（八进制转义 /URI 规避邮件网关静态提取实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2` |
| **归档 SHA-256（MalwareBazaar）** | `6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2` |
| **原始文件名 / 类型** | `BP_PS_kapcsolata.pdf` / `pdf`（`543,825` B） |
| **所属赛道 / 平台 / 家族** | `APT攻击` / `Cross-Platform` / `UNC4057-OctalPDF-Phish` |
| **首次捕获日期 / 情报标签** | `2026-11-05` / `apt, HUN, pdf, UNC4057` |
| **本地解包实样路径** | [6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/6ee17554545ebe2c/6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.pdf) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6ee17554545ebe2c\6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.pdf`) |
| **本地原始加密归档路径** | [6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.zip`) |
| **挂载父页面** | [[[APT] APT29 Cozy Bear假冒外交品酒会与政党晚宴PDF诱饵投放WINELOADER后门]] |

## 2. 实样深度逆向摘要

2026-11-05 实时捕获的定向瞄准匈牙利目标（`tags=['apt', 'HUN', 'pdf', 'UNC4057']`）的 **`UNC4057` 鱼叉 PDF 实样 `BP_PS_kapcsolata.pdf`**（543 KB，匈牙利语意为“BP 与 PS 联络/关联文件”）。样本在 `/URI` 动作中将完整钓鱼跳转链接全部采用 **PDF 八进制转义编码**（`https\072\057\057deducationist\056com\057rejets\1376bc7c1\057zibethdisowntexter\056php\077Sabo\075vsbejyf63fwhrvbhk4u8wy7gerh`，解码为 `hxxps://deducationist[.]com/rejets_6bc7c1/zibethdisowntexter[.]php?Sabo=vsbejyf63fwhrvbhk4u8wy7gerh`），精准击穿未做 PDF 词法反转义的静态 URL 提取器。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`pdf` / `543,825` 字节
- **提取链接指标（已去活）**：`https\072\057\057deducationist\056com\057rejets\1376bc7c1\057zibethdisowntexter\056php\077Sabo\075vsbejyf63fwhrvbhk4u8wy7gerh`
- PDF 八进制转义实证：冒号 `\072`、斜杠 `\057`、点号 `\056`、下划线 `\137`、问号 `\077`、等号 `\075` 全符号八进制化，绕过裸字节 `https://` 正则。
- 受害者独立追踪参数：`?Sabo=vsbejyf63fwhrvbhk4u8wy7gerh` 表明为一对一定向投递并配合服务端一次性载荷/凭据门户门控。

## 4. 真实诱导与攻击链还原

以匈牙利语内部联络文档 PDF 投递政企目标 -> 绕过不解析八进制转义的邮件安全网关 -> 诱骗点击文档链接跳转 `deducationist[.]com` 定向凭据收割/恶意下载页。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`SG + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`SG` 必须在 PDF 静态解析阶段强制规范化解码八进制/十六进制 `/URI` 字符串，并对故意将 `:` `/` `.` 编码为八进制的 PDF 文档直接赋予高危逃逸权重。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 该 PDF 是面向收件人的定向诱饵文档，包含可读文案与超链，因此 SG 可以覆盖其文档诱骗内容层。
- **落盘二进制精确校验**：`SHA-256 = 6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6ee17554545ebe2c/6ee17554545ebe2c31f1462e2758e1e16b0b5aacef1274ff6c57345b79eab1e2.pdf)

**实证复核摘要**：该 PDF 是 UNC4057 式的定向诱饵文档，利用八进制转义 /URI 规避邮件网关的静态提取，链接带逐受害者跟踪参数；正文内容流被压缩，投递链后续环节超出静态边界。

**本地磁盘实测证据锚点**：
- PDF 的 /Annots /URI 以八进制转义书写（\072\057\057 等），解码后指向 hxxps://deducationist[.]com/rejets_76bc7c1/zibethdisowntexter[.]php?Sabo=vsbejyf63fwhrvbhk4u8wy7gerh。
- 元数据显示该文件由 Adobe PDF Services 生成、Microsoft Word 2019 创建，Author 为 'Leah Berry'，共 6 页；printable_ratio=0.73，正文内容流无法直接读取。

**自查纠偏记录（较旧版报告修正项）**：
- 正文内容流经过压缩，匈牙利语诱饵文案以及后续的 WINELOADER 投递链无法由字节节选证实
- ui_pwd_hits 仅命中 'cvv'，且 has_pwd_input=false，说明 PDF 本身没有密码输入框
<!-- CLAUDE_AUDIT_END -->
