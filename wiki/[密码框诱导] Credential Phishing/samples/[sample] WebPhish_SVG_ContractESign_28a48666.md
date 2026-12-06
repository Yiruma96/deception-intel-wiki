---
title: "[sample] WebPhish_SVG_ContractESign_28a48666（2025-10 定向企业合同电子签.pdf.svg钓鱼+Base64混淆跳转）"
category: 密码框诱导
platform: Web/SVG
family: SVG-ESignPhish
sha256: 28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313
first_seen: 2025-10-07
parent_event: "[[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\28a486666e96bc99\28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\28a486666e96bc994ba6f417eb84be2d1ee724d1d59e21efb560e4c01a019313.zip"
attack_surface: ["browser_svg_phish_redirector", "fake_esignature_document_lure"]
coercion_mechanisms: ["targeted_corporate_contract_esign_lure", "expiration_date_urgency_coercion"]
evasion_techniques: ["double_extension_pdf_svg", "randomized_atob_wrapper_obfuscation", "recipient_personalized_svg_render"]
solvable_layers: ["page-tagger", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 密码框诱导, SVG-ESignPhish]
created: 2026-12-06
updated: 2026-12-06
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
