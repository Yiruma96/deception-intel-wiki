---
title: "[sample] WebPhish_SVG_GermanInvoice471B_9966344d（2026-02 仅471字节德语发票极简SVG foreignObject跳转器）"
category: 密码框诱导
platform: Web
family: SVG-MicroRedirectPhish
sha256: 9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622
first_seen: 2026-02-10
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9966344d07d7e636\\9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.zip"
attack_surface: ["svg_foreignobject_script_redirect", "tracked_external_redirector"]
coercion_mechanisms: ["tracked_external_redirect_lure"]
evasion_techniques: ["ultra_minimal_471b_svg", "foreignobject_script_wrapping", "zero_visible_text"]
solvable_layers: ["SG", "HSDR"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 密码框诱导, SVG-MicroRedirectPhish]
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR` — 该样本是 471 字节明文 SVG，SG 可直接提取 external script src（外部脚本地址）、foreignObject 结构与追踪参数，因此静态层对载体本身完全可解；落地页不在样本内，SG 只承诺覆盖载体层。
- **落盘二进制精确校验**：`SHA-256 = 9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9966344d07d7e636/9966344d07d7e6363260d0b8330d67fedc108efc79d462ab9919bbfdbce71622.svg)

**实证复核摘要**：本地实测为 471 字节明文 SVG，SHA-256 与文件名一致，结构为 foreignObject 包裹的 XHTML body，其中通过 <script src> 加载 hxxps://tomswyers[.]com/?u=... 唯一外链，具备按个体追踪的跳转器特征。该载体本身无可见文本、无图像、无密码输入框，也不含落地页内容，因此只能确认它是外部脚本加载式钓鱼跳转载体，无法在字节层证实目标页面为登录钓鱼页。原报告中的德语发票文件名、捕获日期与具体诱饵主题均无法从 ground_truth 复核，应作为外部元数据另行标注。

**本地磁盘实测证据锚点**：
- 文件实测 471 字节，SHA-256 9966344d…e71622 与文件名一致，magic 为 XML 头，确认为明文 SVG。
- foreignObject 内的 XHTML body 通过 <script src="hxxps://tomswyers[.]com/?u=s4xy7qaxx2hlwzxcrde2rha"> 加载唯一外部脚本，URL 含个体追踪参数。
- 全文无可见文本、无图像元素、无密码输入框，SVG 仅作外部脚本加载与跳转载荷。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告标注的原始文件名「6014_25-006327RP_Rechnung_Quittung_Gutschrift_(Normalpapier)_Firma_1.svg」、德语发票诱饵与 2026-02-10 捕获日期，在 ground_truth 中无对应字段（文件名仅为哈希），无法复核。
- 原报告称跳转目标为「外部钓鱼登录站」，但 ground_truth 仅提供 hxxps://tomswyers[.]com/?u=... 外链，未含落地页内容，无法证实存在登录框或密码窃取表单。
- 原报告称「仅靠 foreignObject 重定向」，实测机制为 foreignObject 内嵌外部 <script src> 加载，应精确表述为脚本加载式跳转，而非纯 SVG 重定向。
<!-- CLAUDE_AUDIT_END -->
