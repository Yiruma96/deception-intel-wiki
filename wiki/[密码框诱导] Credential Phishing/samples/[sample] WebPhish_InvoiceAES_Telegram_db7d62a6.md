---
title: "[sample] WebPhish_InvoiceAES_Telegram_db7d62a6（AES客户端加密HTML发票钓鱼+IP地理定位+硬编码Telegram Bot外传）"
category: 密码框诱导
platform: Web/HTML
family: InvoiceAES-TelegramPhish
sha256: db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f
first_seen: 2025-07-25
parent_event: "[[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]]"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\db7d62a6f2efa571\db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.js"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\db7d62a6f2efa57163ff7380ff561ca89b32a86c9da12904779d5acd93afbe4f.zip"
attack_surface: ["web_html_attachment_phish", "web_credential_form_telegram_exfil"]
coercion_mechanisms: ["invoice_sign_in_to_view_lure", "prefilled_victim_email_box"]
evasion_techniques: ["cryptojs_aes_encrypted_dom", "hardcoded_telegram_bot_api_exfil", "client_ip_geolocation_enrichment"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent", "SG"]
tags: [实测在野样本, 个案逆向剖析, Web/HTML, 密码框诱导, InvoiceAES-TelegramPhish]
created: 2026-12-06
updated: 2026-12-06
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
