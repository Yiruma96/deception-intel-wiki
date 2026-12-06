---
title: "[sample] WebPhish_SVG_GermanInvoice471B_9966344d（2026-02 仅471字节德语发票极简SVG foreignObject跳转器）"
category: 密码框诱导
platform: Web/SVG
family: SVG-MicroRedirectPhish
sha256: 9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622
first_seen: 2026-02-10
parent_event: "[[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9966344d07d7e636\9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.zip"
attack_surface: ["browser_svg_foreignobject_phish"]
coercion_mechanisms: ["german_invoice_receipt_attachment_lure"]
evasion_techniques: ["ultra_minimal_471_byte_svg", "zero_visible_text_body", "foreignobject_instant_redirect"]
solvable_layers: ["page-tagger", "HSDR", "SG"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 密码框诱导, SVG-MicroRedirectPhish]
created: 2026-12-06
updated: 2026-12-06
---

# [sample] WebPhish_SVG_GermanInvoice471B_9966344d（2026-02 仅471字节德语发票极简SVG foreignObject跳转器）

> **一句话核心结论**：2026-02-10 捕获的极简 **471 字节**德语发票/收据 SVG 附件（`6014_25-006327RP_Rechnung_Quittung_Gutschrift_(Normalpapier)_Firma_1.svg`），零可见文本、零图像绘制，仅靠 `<foreignObject>` 将浏览器瞬间重定向至含唯一追踪码的外部钓鱼登录站 `tomswyers[.]com/?u=...`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622` |
| 威胁家族 / 平台 | **SVG-MicroRedirectPhish** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2026-02-10` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |
| 原始样本名 / 体积 | `6014_25-006327RP_Rechnung_Quittung_Gutschrift_(Normalpapier)_Firma_1.svg` / `471` 字节 |
| 静态脚本与结构特征 | `svg_foreignObject` |
| 本地样本实体路径 | [9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9966344d07d7e636/9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9966344d07d7e636\9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.svg`) |
| 本地加密归档包（密码 `infected`） | [9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **极简 471 字节绕过内容分类器**：整份附件没有任何可供 NLP/OCR 分析的正文文字或图形元素，所有社工诱导全部浓缩于高度逼真的德语财务凭证文件名（Rechnung/Quittung/Gutschrift）中。
- **瞬间跨站跳转**：打开附件即借 `<foreignObject>` 跳转至 `hxxps://tomswyers[.]com/?u=s4xy7qaxx2hlwzxcrde2rha` 拉取动态钓鱼登录框，对依赖页面正文长度的浅层规则构成典型对抗。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | `< 1 KB` 且零矢量绘图元素却含 `<foreignObject>` 外域重定向的 SVG 文件本身即极高异常 | **直接命中** |
| `page-tagger` / `HSDR` | 追踪本地 SVG 附件触发的外域登录页落地并在落地页实施凭据框拦截 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_foreignobject_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`german_invoice_receipt_attachment_lure`
- **对抗规避手法（`evasion_techniques`）**：`ultra_minimal_471_byte_svg`, `zero_visible_text_body`, `foreignobject_instant_redirect`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `SG`
