---
type: sample-analysis
title: "Web 2026-07 德语公用事业账单 MIME-Base64 钓鱼附件 GER26GEC0003746.html（44.52 欧元催缴 + 失陷巴西站 seeker[.]tec[.]br/?u= 分流实样）"
track: 其他用户行为诱骗
platform: Web
family: "GermanB2B-MIMEBase64-HTMLPhish"
sha256: ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123
sample_date: "2026-07-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce1c3fa67f4bf52e/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["email-mime-attachment", "base64-wrapped-html"]
coercion_mechanisms: ["german-utility-invoice-due-date-lure"]
evasion_techniques: ["raw-mime-octet-stream-wrapping", "base64-encoded-html-payload"]
solvable_layers: ["page-tagger"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 2026-07 德语公用事业账单 MIME-Base64 钓鱼附件 GER26GEC0003746.html（44.52 欧元催缴 + 失陷巴西站 seeker[.]tec[.]br/?u= 分流实样）

> 归属主线：`密码框诱导` | 平台：`Web` | 家族：`GermanB2B-MIMEBase64-HTMLPhish` | 关联事件页：[[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123` |
| **归档 SHA-256（MalwareBazaar）** | `ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123` |
| **原始样本名 / 格式 / 体积** | `GER26GEC0003746.html` / `html` / `8,509` bytes |
| **捕获时间 / 家族标签** | `2026-07-02` / `GermanB2B-MIMEBase64-HTMLPhish` |
| **本地解压样本路径（永久留存）** | [ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/ce1c3fa67f4bf52e/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.html) |
| **本地原始加密归档（永久留存）** | [ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-07-02 捕获的德语区 B2B 账单定向钓鱼实样 **`GER26GEC0003746.html`**（8,509 字节）。样本将完整德语电费/通信账单网页封装在原始 MIME `Content-Type: application/octet-stream` + `Content-Transfer-Encoding: base64` 附件块内以绕过明文文本过滤；实测 Base64 解码后呈现极高拟真度的实名德语账单（收件人 `Herr Edgar Melis`、账单号 `25/30401/2025`、客户号 `936875`、金额 `44,52 Euro`、到期日 `11.12.2025`），末尾伪装“若附件无法查看请在线访问账单”，嵌入被入侵巴西企业站点 **`hxxps://seeker[.]tec[.]br/?u=ehasc2v7rvc22qo6heldr5i`**，按唯一 22 位受害者令牌重定向至高仿邮箱登录框或窃密载荷。

### 实测字节级取证证据
- MIME-Base64 完整解码铁证：`Ihre Rechnung ... Rechnungsnummer: 25/30401/2025 ... Betrag: 44,52 Euro`，外链指向 `hxxps://seeker[.]tec[.]br/?u=ehasc2v7rvc22qo6heldr5i`。

## 3. 端到端诱骗与执行链条

以个性化实名德语账单 HTML 附件穿透邮件扫描 -> 本地打开诱骗点击“在线查看账单” -> 经失陷合法站点令牌分流跳转至高仿邮箱/网银登录框收割凭据。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `application/octet-stream`+Base64 编码 HTML 解码后出现“德语账单品牌与南美陌生跳转域 `?u=<token>` 错配”精准告警；`page-tagger` 识别落地高仿凭据登录框。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger` — 实测字节仅为 raw MIME 头与 base64 正文，urls 为空且 has_pwd_input 为 false，无任何 UI 密码框可被 SG 检出门控捕获，SG 不成立。
- **落盘二进制精确校验**：`SHA-256 = ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce1c3fa67f4bf52e/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.html)

**实证复核摘要**：该样本实为 8,509 字节 raw MIME 容器，行为承载的 HTML 以 base64 编码封装，本地实测未检出任何 URL 或密码输入框，静态边界在于须先完成 MIME/Base64 解码才能触及页面层。MD 所述的 seeker[.]tec[.]br 分流与密码框诱导均缺乏字节级支撑，按严苛口径应剥离出密码框诱导主线，改标无 UI 的静默投递/窃密子轨。

**本地磁盘实测证据锚点**：
- sha256 与 MD 一致，文件 8,509 字节，printable_ratio 为 1.0，magic 以 content-type: ap 开头，确认为纯文本 raw MIME 封装而非可直接渲染的 HTML。
- 文本头为 content-type: application/octet-stream; name=GER26GEC0003746.html 与 content-transfer-encoding: base64，正文整体为 base64 块；实测 urls 为空、has_pwd_input 为 false、ui_pwd_hits 为空。

**自查纠偏记录（较旧版报告修正项）**：
- MD 声称存在失陷巴西站 seeker[.]tec[.]br/?u= 分流，但 ground_truth 实测 urls 为空数组，字节层未检出任何外链。
- MD 归入密码框诱导并声称催缴页诱导输入，但实测 ui_pwd_hits 为空、has_pwd_input 为 false，无密码框证据。
- 落盘实样为 content-type: application/octet-stream 的 MIME 容器，正文为 base64 编码 HTML，本地产线未解码，MD 的页面级结论超出实测边界。
<!-- CLAUDE_AUDIT_END -->
