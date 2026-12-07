---
type: sample-analysis
title: "Web 2026-07 德语公用事业账单 MIME-Base64 钓鱼附件 GER26GEC0003746.html（44.52 欧元催缴 + 失陷巴西站 seeker[.]tec[.]br/?u= 分流实样）"
track: "密码框诱导"
platform: "Web"
family: "GermanB2B-MIMEBase64-HTMLPhish"
sha256: "ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123"
sample_date: "2026-07-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ce1c3fa67f4bf52e/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ce1c3fa67f4bf52e9987dbc10abe0f109199dca35db4ea83cf56f01c85b7d123.zip"
parent_page: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
attack_surface: ["Email-MIME-Base64-HTML-Attachment", "Compromised-Site-Phishing-Redirect"]
coercion_mechanisms: ["german-utility-monthly-invoice-due-date-lure"]
evasion_techniques: ["raw-mime-octet-stream-base64-html-wrapping", "compromised-smb-site-tokenized-redirect"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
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
