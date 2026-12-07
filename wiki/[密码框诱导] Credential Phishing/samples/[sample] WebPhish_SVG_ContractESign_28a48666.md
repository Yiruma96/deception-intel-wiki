---
title: "[sample] WebPhish_SVG_ContractESign_28a48666（2025-10 定向企业合同电子签.pdf.svg钓鱼+Base64混淆跳转）"
category: 密码框诱导
platform: Web
family: SVG-ESignPhish
sha256: 28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313
first_seen: 2025-10-07
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\28a486666e96bc99\\28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.zip"
attack_surface: ["svg_browser_phish_redirector", "esign_document_lure"]
coercion_mechanisms: ["contract_esign_urgency", "personalized_recipient_lure"]
evasion_techniques: ["double_extension_svg", "atob_multivar_obfuscation"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 密码框诱导, SVG-ESignPhish]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebPhish_SVG_ContractESign_28a48666（2025-10 定向企业合同电子签.pdf.svg钓鱼+Base64混淆跳转）

> **一句话核心结论**：215 KB 企业定向电子签合同钓鱼 SVG（`Contract_Agreement-2025_3395SLE_e-SignatureRequired898841_395.pdf.svg`），精准定制收件人公司与邮箱 `heidi.envis@quintessencegb.com` 及截止日紧迫提示，以多变量垃圾混淆 + `atob()` 隐藏真实钓鱼表单入口。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313` |
| 威胁家族 / 平台 | **SVG-ESignPhish** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2025-10-07` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |
| 原始样本名 / 体积 | `Contract_Agreement-2025_3395SLE_e-SignatureRequired898841_395.pdf.svg` / `215,920` 字节 |
| 静态脚本与结构特征 | `atob` |
| 本地样本实体路径 | [28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/28a486666e96bc99/28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\28a486666e96bc99\28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.svg`) |
| 本地加密归档包（密码 `infected`） | [28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高度定向企业社工文案**：SVG 矢量卡片直接渲染收件人专属信息（`Document Name: [Quintessencegb]Contract_Agreement-e-SignatureRequired2025SLE395.pdf`、`Recipient: heidi.envis@quintessencegb.com`、`Expiration Date: 22 October 2025`）与醒目 `VIEW DOCUMENT` 按钮。
- **双扩展名与脚本混淆**：采用 `.pdf.svg` 双扩展名掩饰矢量可执行身份，`<script>` 中插入随机变量与封装函数 `mdzqCyaPhI(d) { return atob(d); }` 延迟解码目标钓鱼链接。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别 `.pdf.svg` 内渲染电子签合同卡片 + `VIEW DOCUMENT` 跳转凭据采集页 | **直接命中** |
| `3B-Agent` | 结合附件格式异常（SVG 伪装 PDF 电子签）阻断后续凭据输入 | **直接命中** |
| `SG` | 检出 `.pdf.svg` 命名 + 混淆 `atob` 解码脚本 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_phish_redirector`, `fake_esignature_document_lure`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`targeted_corporate_contract_esign_lure`, `expiration_date_urgency_coercion`
- **对抗规避手法（`evasion_techniques`）**：`double_extension_pdf_svg`, `randomized_atob_wrapper_obfuscation`, `recipient_personalized_svg_render`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 含 SG：正文全部可读，SVG 内嵌脚本、atob 混淆与 .pdf.svg 双扩展名均为静态可判特征。
- **落盘二进制精确校验**：`SHA-256 = 28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/28a486666e96bc99/28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.svg)

**实证复核摘要**：215 KB 电子签 SVG 诱饵，正文完全可读，尾部脚本以 atob 与随机延时构造单次点击跳转，属网页凭据钓鱼引流前端；静态边界内未见任何密码表单组件，故实为跳转器而非表单页。

**本地磁盘实测证据锚点**：
- 尾部 <script> 以垃圾变量名包裹 atob，解码 base64 得到 `heidi.envis@quintessencegb[.]com`，单次点击后经 400–1000 ms 随机延时改写 location
- 文件 215,920 字节、printable_ratio=1.0、magic 起始为 `<svg ...`，与 MD 所称 .pdf.svg 双扩展电子签诱饵一致

**自查纠偏记录（较旧版报告修正项）**：
- MD 称 atob 隐藏“真实钓鱼表单入口”，实测 base64 解码结果为收件人邮箱地址而非表单 URL，最终链接由前缀函数二次拼接，证据表述需改写
- 文件自身无密码输入框（has_pwd_input=false），urls 为空，实为点击后跳转的引流组件而非表单页
<!-- CLAUDE_AUDIT_END -->
