---
title: "[sample] WebPhish_ReplyChainOETSV_8c4ce7b0（2026-11 劫持奥地利机构真实往来邮件会话Rechnung AR 26-6955.html定向钓鱼跳转）"
category: 密码框诱导
platform: Web
family: ReplyChain-InvoicePhish
sha256: 8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a
first_seen: 2026-11-30
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8c4ce7b0474d0fa0\\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip"
attack_surface: ["web_email_thread_hijack_phish", "external_credential_redirect"]
coercion_mechanisms: ["stolen_real_business_email_thread_context", "invoice_payment_lure"]
evasion_techniques: ["microsoft_office_omml_html_wrapper", "per_victim_tracking_token_redirect"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, 密码框诱导, ReplyChain-InvoicePhish]
created: 2026-12-07
updated: 2026-12-07
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] WebPhish_ReplyChainOETSV_8c4ce7b0（2026-11 劫持奥地利机构真实往来邮件会话Rechnung AR 26-6955.html定向钓鱼跳转）

> **一句话核心结论**：2026-11-30 捕获的真实往来邮件劫持（Thread Hijacking）HTML 样本 `Rechnung AR 26-6955.html`，套用 Microsoft Office OMML 格式完整内嵌奥地利协会真实转账对话上下文，借 `?u=vc5ifi44...` 唯一追踪码引流至外域 `besbolkita[.]com` 窃取财务凭据。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| 核心载荷 SHA-256（字节级实算） | `8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a` |
| 威胁家族 / 平台 / 日期 | **ReplyChain-InvoicePhish** / Web/HTML / `2026-11-30` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |
| 原始文件名 / 体积 | `Rechnung AR 26-6955.html` / `2,663` 字节 |
| 本地样本实体路径 | [8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c4ce7b0474d0fa0/8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8c4ce7b0474d0fa0\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html`) |
| 本地加密归档包（密码 `infected`） | [8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **高逼真度会话劫持语境**：正文保留发件人、收件人、日期与熟人问候（`"Guten Abend Manfred, anbei die Rechnung des ÖTSV zur Überweisung."`），极大降低企业财务警惕；点击账单即导向非关联钓鱼域 `hxxps://besbolkita[.]com/?u=vc5ifi44cbeqyknuo2t7myq`。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `SG` | 静态核验签名链伪冒（`io.trezor.*`/`AppleApp`）、离线 HTML/HTA 多态头、OLE2 走私与 DoH/PHP C2 特征 | 辅助 |
| `HSDR` | 监测运行期触发假密码框、钱包客户端替换、屏外 `mshta` 进程、`UAC_TIMEOUT_MS` 关联 MSI 安装与剪贴板运行框执行 | **直接命中** |
| `page-tagger` / `3B-Agent` | 识别高仿 Adobe/ShareFile/Zoom/Google Meet 视觉界面、贝叶斯新闻投毒、往来邮件劫持与强诱切 Safari 水坑页 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_email_thread_hijack_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`stolen_real_business_email_thread_context`, `invoice_bank_transfer_lure`
- **对抗规避手法（`evasion_techniques`）**：`microsoft_office_omml_html_wrapper`, `per_victim_tracking_token_redirect`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `HSDR`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 样本为桌面邮件客户端渲染的网页附件，诱骗交互与跳转均发生在页面级 HTML 内，没有挂载到端侧 UI 的文本注入界面；页面级研判交由 page-tagger 与 HSDR，因此不含 SG。
- **落盘二进制精确校验**：`SHA-256 = 8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8c4ce7b0474d0fa0/8c4ce7b0474d0fa030d79524831f6caaf0a2500971a42e0d7e9f514f0689891a.html)

**实证复核摘要**：该样本是 2.6KB 由 Microsoft Word 导出的德语发票回复会话 HTML，实测含奥地利舞蹈运动协会的真实签名（+43 电话、office@oetsv[.]at）与带唯一追踪码的外域跳转链接 hxxps://besbolkita[.]com/?u=...。页面本体没有密码框，凭据采集发生在样本之外的外域落地页，静态分析的边界仅限于诱饵文本与跳转 URL。原报告所述的「Office OMML 包装」与「劫持真实会话」和字节吻合，但落地页的窃密行为不可验证；追踪码结构符合托管式凭据钓鱼套件的特征，这一判断属于推断。

**本地磁盘实测证据锚点**：
- 实测 2,663 字节，为 Microsoft Word 15 (filtered medium) 导出的 HTML，含 Office 的 VML/OMML 命名空间（schemas[.]microsoft[.]com 等）。
- 正文为德语协会往来邮件「Guten Abend Manfred, anbei die Rechnung...」，并带有 +43 (664) 750 21 615 电话与 office@oetsv[.]at 签名。
- 样本中唯一的外链是 hxxps://besbolkita[.]com/?u=vc5ifi44cbeqyknuo2t7myq，其中包含逐受害者的追踪参数；页面本身没有密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称样本「窃取财务凭据」，但样本本体没有密码输入框，真正采集凭据的落地页 hxxps://besbolkita[.]com 的内容不在样本内，无法静态验证。
- 原 MD 所记原始文件名「Rechnung AR 26-6955.html」在 ground_truth 中对应的文件名为哈希.html，无法从磁盘侧证。
<!-- CLAUDE_AUDIT_END -->
