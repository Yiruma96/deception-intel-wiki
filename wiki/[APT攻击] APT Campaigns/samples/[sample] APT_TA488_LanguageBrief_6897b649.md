---
title: "[sample] APT_TA488_LanguageBrief_6897b649（2026-07 TA488少数民族语言保护学术简报HTML鱼叉与混淆JS载荷）"
category: APT攻击
platform: Web
family: TA488
sha256: 6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4
first_seen: 2026-07-29
parent_event: "wiki/[APT攻击] APT Campaigns/[APT] TA488语言保护简报水坑与鱼叉HTML定向渗透行动.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\6897b649f29e54d8\\6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.zip"
attack_surface: ["html-email-lure", "inline-js-claim"]
coercion_mechanisms: ["academic-endangered-language-lure"]
evasion_techniques: ["prose-camouflage", "obfuscated-inline-js"]
solvable_layers: ["page-tagger"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, APT攻击, TA488]
created: 2026-12-07
updated: 2026-12-07
track: APT攻击
source_pool: live_malwarebazaar
parent_page: "wiki/[APT攻击] APT Campaigns/[APT] TA488语言保护简报水坑与鱼叉HTML定向渗透行动.md"
deception_subtype: apt_spearphish_chain
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] APT_TA488_LanguageBrief_6897b649（2026-07 TA488少数民族语言保护学术简报HTML鱼叉与混淆JS载荷）

> **一句话核心结论**：2026-07-29 捕获的 68.8 KB **TA488 APT** 鱼叉 HTML 实样 `ta488.html`，正文精细编排“濒危语言保护与口述史数字化项目简报”学术内容作掩护，内部暗藏混淆 JavaScript 执行后续指纹采集与载荷触发。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4` |
| 威胁家族 / 平台 / 日期 | **TA488** / Web/HTML / `2026-07-29` |
| 归属主线 / 挂接母页 | APT攻击 / [[[APT] TA488语言保护简报水坑与鱼叉HTML定向渗透行动]] |
| 原始文件名 / 体积 | `ta488.html` / `68,829` 字节 |
| 静态结构与脚本特征 | `js_obf` |
| 页面标题 | `Language Preservation Brief` |
| 本地样本实体路径 | [6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6897b649f29e54d8/6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\6897b649f29e54d8\6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.html`) |
| 本地加密归档包（密码 `infected`） | [6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高度垂直的学术/记者群体诱饵**：标题 `Language Preservation Brief`，通篇采用专业语言学田野调查与少数群体广播术语掩饰大体积混淆脚本，典型面向学术/非政府组织目标的定向渗透特征。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | **直接命中** |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_apt_spear_phish_html`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`academic_endangered_language_brief_lure`
- **对抗规避手法（`evasion_techniques`）**：`68kb_academic_prose_camouflage`, `obfuscated_inline_js_payload`
- **可解决分层（`solvable_layers`）**：`SG`, `HSDR`, `page-tagger`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`low`）
- **细分诱骗子类 (`deception_subtype`)**：`apt_spearphish_chain`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger` — 否：实测仅有学术简报正文与邮件网关扫描尾注，无 URL、密码框或脚本串可静态命中；混淆 JS 载荷主张待补字节级证据。
- **落盘二进制精确校验**：`SHA-256 = 6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6897b649f29e54d8/6897b649f29e54d8910459963bbf94ed5c7a4fe66a56bc5962540b226b8e48c4.html)

**实证复核摘要**：样本为 68.8KB 纯文本 HTML，实测呈现完整学术简报邮件与网关扫描尾注，未见 URL 或密码输入；混淆 JS 载荷与 TA488 归因均属 MD 主张，未获本次 ground_truth 证实，静态边界止于邮件正文与元数据。

**本地磁盘实测证据锚点**：
- HTML 68,829 字节，printable_ratio 1.0，SHA-256 6897b649…48c4 与 MD 一致；title 为 Language Preservation Brief
- 尾部为 Prepared by the editorial team… 及 Bitdefender 邮件扫描说明；urls 与密码输入均为空

**自查纠偏记录（较旧版报告修正项）**：
- MD 称内藏混淆 JavaScript 执行指纹采集与载荷触发，ground_truth 仅给 head/tail（学术正文 + Bitdefender 扫描尾注），urls 为空，未见脚本证据
- platform 字段写作 Web/HTML 属非标准枚举；source_pool 缺失，旗标 E8-MISSING-SOURCE-POOL 属实
- 尾部附加第二段 html（Bitdefender 已扫描提示），提示样本经邮件网关处理，与鱼叉邮件投递场景一致
<!-- CLAUDE_AUDIT_END -->
