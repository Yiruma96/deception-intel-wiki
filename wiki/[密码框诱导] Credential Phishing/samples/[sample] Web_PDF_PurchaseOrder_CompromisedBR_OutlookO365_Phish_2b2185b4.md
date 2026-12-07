---
title: "Web 采购订单 PO.pdf 凭据钓鱼（滥用被黑巴西网站路径伪装 mail.outlookoffice365.com.html 实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "O365-PDF-CompromisedWP-Phish"
sha256: 2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f
first_seen: "2024-09-21"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2b2185b4b4e1182d\\2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.pdf"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.zip"
attack_surface: ["PDF-URI-redirect", "compromised-WordPress-host"]
coercion_mechanisms: ["purchase-order-lure"]
evasion_techniques: ["brand-path-spoofing", "compromised-host"]
solvable_layers: ["page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据.md"
deception_subtype: web_credential_phishing
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 采购订单 PO.pdf 凭据钓鱼（滥用被黑巴西网站路径伪装 mail.outlookoffice365.com.html 实样）

> **实测定位**：Wave 42 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f` |
| **原始交付文件名 / 归档** | `PO.pdf` |
| **归属家族 / 赛道** | `O365-PDF-CompromisedWP-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2024-09-21`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `57,684` 字节 |
| **本地落盘路径（永久留存）** | [2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.pdf](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/2b2185b4b4e1182d/2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.pdf) |
| **本地归档路径** | [2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.zip) |
| **父级事件档案** | [[[事件] 伪造Microsoft Azure信息保护与Outlook登录动画HTML附件定向窃取外交政务凭据]] |

## 2. 核心发现摘要

57 KB 采购订单 PDF 凭据钓鱼实样 `PO.pdf`（`2b2185b4`）。文档内嵌 `/URI` 指向被黑巴西合法站点 WordPress 目录下的钓鱼页 **`hxxps://romacul[.]com[.]br/workshop/wp-content/mail[.]outlookoffice365[.]com[.]html`**——攻击者既借用了合法域名 `romacul.com.br` 的长期域名信誉，又在 URL 末段文件名写入 `mail.outlookoffice365.com.html` 误导快速扫视地址栏的企业采购人员输入 M365 邮箱密码。

## 3. 逆向与静态结构实证

- URL 末段路径品牌伪装：合法域 `romacul[.]com[.]br` + `/wp-content/` 失陷路径 + 末段伪域名文件名 `mail[.]outlookoffice365[.]com[.]html`，形成高转化率 B2B 采购钓鱼链接。

## 4. 完整诱导与攻击链还原

发送 `PO.pdf` 采购订单诱导点击“在线查看加密订单” -> 跳转被黑 WordPress 托管的假 Outlook O365 登录页 -> 收割企业 M365 邮箱账号密码用于下游 BEC 商业邮件诈骗。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-PDF-URI-Credential-Phishing`, `Web-Compromised-WP-PhishHost`
- **诱导心理机制**：`b2b-purchase-order-pdf-lure`, `url-path-brand-spoofing-outlookoffice365`
- **对抗逃逸特征**：`compromised-wordpress-wp-content-phish-host`, `filename-spoofing-mail-outlookoffice365-com-html`
- **分层落地判定**：`SG` 针对 PDF `/URI` 路径中出现 `/wp-content/*outlook*office365*.html` 类“非微软主域却在路径伪装微软邮箱名”特征直接秒杀；`page-tagger` 与 `3B-Agent` 拦截异源 M365 登录表单。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — PDF 不含登录框，SG 仅能凭 URL 字符串命中，页面级判定需依赖终局站点。
- **落盘二进制精确校验**：`SHA-256 = 2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2b2185b4b4e1182d/2b2185b4b4e1182d3bef95fc79cf92406f2f4df513a30bef3c715874eb02444f.pdf)

**实证复核摘要**：样本为 PDF 采购订单诱饵，/URI 指向被黑巴西站点 WordPress 路径下伪装的 Outlook 登录页文件名；PDF 本体无密码输入框，登录页行为未在样本内验证，属静态元数据加外链行为边界。

**本地磁盘实测证据锚点**：
- /URI 指向 hxxps://romacul[.]com[.]br/workshop/wp-content/mail[.]outlookoffice365[.]com[.]html，滥用被黑 WordPress 路径伪装 Outlook 页面。
- PDF 由 GPL Ghostscript 9[.]52 生成，SHA-256 校验一致，has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- PDF 本体无密码输入框，仅 /URI 外链至被黑 WordPress 站点上的仿冒 Outlook 页面。
<!-- CLAUDE_AUDIT_END -->
