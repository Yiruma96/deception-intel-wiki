---
title: "[sample] WebPhish_InvoiceAES_Telegram_db7d62a6（AES客户端加密HTML发票钓鱼+IP地理定位+硬编码Telegram Bot外传）"
category: 密码框诱导
platform: Web
family: InvoiceAES-TelegramPhish
sha256: db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f
first_seen: 2025-07-25
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\db7d62a6f2efa571\\db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.js"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.zip"
attack_surface: ["html_document_rendered_in_browser", "external_cdn_script_dependency", "telegram_bot_api_exfil"]
coercion_mechanisms: ["hardcoded_target_email_personalization", "runtime_decrypted_lure_display"]
evasion_techniques: ["cryptojs_aes_encrypted_dom", "telegram_bot_c2_exfil", "client_ip_geolocation_enrichment"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, 密码框诱导, InvoiceAES-TelegramPhish]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebPhish_InvoiceAES_Telegram_db7d62a6（AES客户端加密HTML发票钓鱼+IP地理定位+硬编码Telegram Bot外传）

> **一句话核心结论**：72 KB 离线发票钓鱼文件 `INVOICE.HTML`，利用 `CryptoJS.AES.decrypt` 在浏览器端运行期动态解密 `SIGN IN TO VIEW DOCUMENT` 密码表单（预填目标 `mars@mv.ru`），先查 `api[.]ipify[.]org` 与 `ip-api[.]com` 富化受害者 IP 地理信息，再将凭据直传硬编码 Telegram Bot 接口。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f` |
| 威胁家族 / 平台 | **InvoiceAES-TelegramPhish** / Web/HTML |
| 捕获日期（MalwareBazaar） | `2025-07-25` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |
| 原始样本名 / 体积 | `INVOICE.HTML` / `72,367` 字节 |
| 静态脚本与结构特征 | `form_or_xhr, saas_exfil, redirect` |
| 本地样本实体路径 | [db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.js](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/db7d62a6f2efa571/db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.js) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\db7d62a6f2efa571\db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.js`) |
| 本地加密归档包（密码 `infected`） | [db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **客户端 AES 动态解密 DOM 规避邮件网关**：核心登录界面不在源码明文出现，而是通过 CDN 引入 `crypto-js/4.0.0` 并以硬编码 Key/IV 在本地解密还原 `"SIGN IN TO VIEW DOCUMENT"` 凭据框，绕过基于 HTML 关键词的网关检测。
- **受害者预填与 Telegram 零自建服务器外传**：脚本硬编码目标邮箱变量 `box = "mars@mv.ru"`、Telegram Bot 通道与 `chat_id = "6282995933"`，同时调用 `ipify` 与 `ip-api` 采集公网 IP 位置随口令一并外传。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 渲染态页面清晰呈现“查看发票文档需登录邮箱”密码框，不受静态 AES 加密影响 | **直接命中** |
| `HSDR` | 监测离线 HTML 源页直接向 `api[.]telegram[.]org/bot*` 发送表单凭据 POST | **直接命中** |
| `3B-Agent` | 识别静态发票附件要求输入企业邮箱密码并回传即时通讯机器人的强矛盾 | **直接命中** |
| `SG` | 静态检出 `CryptoJS.AES.decrypt` + `api.telegram.org/bot` + `ipify` 三元组合 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_html_attachment_phish`, `web_credential_form_telegram_exfil`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`invoice_sign_in_to_view_lure`, `prefilled_victim_email_box`
- **对抗规避手法（`evasion_techniques`）**：`cryptojs_aes_encrypted_dom`, `hardcoded_telegram_bot_api_exfil`, `client_ip_geolocation_enrichment`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 明文包装层含硬编码 Telegram Bot 外传端点、CryptoJS AES 解密后经 document.write 注入 DOM、以及 ipify/ip-api 客户端 IP 地理定位，属可静态触发的恶意加载器特征，故保留 SG；但解密后的诱饵 UI 静态不可见，SG 只能命中包装层，不能宣称静态可见密码框。
- **落盘二进制精确校验**：`SHA-256 = db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/db7d62a6f2efa571/db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.js)

**实证复核摘要**：该样本为 72,367 字节、以 `</script><html>` 开头的 HTML/JS 混合体，明文包装层可字节级核验：硬编码 Telegram Bot token/chat_id 的外传通道、`api[.]ipify[.]org` 与 `ip-api[.]com` 的客户端 IP 查询，以及硬编码 key/iv 的 CryptoJS AES 解密 + `document[.]write` DOM 注入。真实诱饵页面仅在浏览器运行期解密渲染，静态取证无法观测密码表单明文，`has_pwd_input: false` 系加密所致而非确证无 UI，故原报告关于「SIGN IN TO VIEW DOCUMENT」文案与预填邮箱的描述只能视为推断。综合 Telegram 外传通道与运行期解密注入结构，该样本可定性为 Web 凭据钓鱼页，但静态层的诚实边界应表述为“明文包装层深验、诱饵 UI 加密不可见”。

**本地磁盘实测证据锚点**：
- 实算 SHA-256 与磁盘文件名一致（`db7d62a6…`，72,367 字节）；明文段硬编码 Telegram Bot token（`7550809497:AAHb4dq5_…` 已截断）与 `chat_id = "6282995933"`，外传端点 `hxxps://api[.]telegram[.]org/bot`。
- 文件尾部为 `CryptoJS[.]AES[.]decrypt`（硬编码 key `8525965283890`、iv `4842043763`）并以 `document[.]write` 注入 DOM，真实诱饵页面仅在运行期渲染，静态扫描因此仅得 `has_pwd_input: false`。
- 明文引用 `hxxps://api[.]ipify[.]org?format=json` 与 `hxxps://ip-api[.]com/${IP}`（含 User-Agent 拼接），并硬编码 `box = "mars@mv[.]ru"`；同时从 `hxxps://cdnjs[.]cloudflare[.]com` 加载 crypto-js 4.0.0 与 jQuery 1.9.1。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言解密后为「SIGN IN TO VIEW DOCUMENT」密码表单并预填目标邮箱，但 ground_truth 仅见 `box = "mars@mv[.]ru"` 变量及 AES 解密 + `document[.]write` 代码，`has_pwd_input: false`；解密后表单文案与“预填”行为无法在字节层证实，属推断性描述。
- 原 MD 的原始文件名 `INVOICE.HTML` 与 MalwareBazaar 捕获日期 `2025-07-25` 不在 ground_truth 字段中；磁盘实体为哈希命名的 `.js` 文件（内容以 `</script><html>` 开头），来源元数据缺乏本地取证支撑。
- 平台口径不一致：MD 记 Web/HTML，落盘扩展名为 `.js`（对应自动化标记 E8-PLATFORM-NONSTANDARD），报告需说明 HTML 文档实体与 `.js` 扩展名的落盘差异。
<!-- CLAUDE_AUDIT_END -->
