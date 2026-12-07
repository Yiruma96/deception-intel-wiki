---
title: "Web 定向瑞士律所 Excel 加密表钓鱼 HTML（Firebase 图床 + ip-api + Telegram Bot 实时回传实样）"
type: sample_analysis
track: 密码框诱导
platform: Web
family: "Excel-TelegramBot-Targeted-Phish"
sha256: 92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e
first_seen: "2024-08-14"
source_pool: live_malwarebazaar
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\92f42c59dadb7965\\92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e.zip"
attack_surface: ["HTML-credential-form", "Telegram-bot-exfil"]
coercion_mechanisms: ["targeted-prefilled-identity", "fake-protected-excel-lure"]
evasion_techniques: ["firebase-storage-asset-hosting", "ip-api-victim-enrichment"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 定向瑞士律所 Excel 加密表钓鱼 HTML（Firebase 图床 + ip-api + Telegram Bot 实时回传实样）

> **实测定位**：Wave 38 真实在野样本个体深度逆向剖析（样本二进制已永久落盘并经字节级 SHA-256 校验，服务于评审委员会手法比例统计与端侧四层防御可解决率实证）。

## 1. 样本身份与本地落盘台账

| 字段 | 实测核验值 |
|---|---|
| **样本 SHA-256** | `92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e` |
| **原始交付文件名 / 归档** | `BLINV-67667466666.xlxs  (8).HtM` |
| **归属家族 / 赛道** | `Excel-TelegramBot-Targeted-Phish` / **密码框诱导**（`Web`） |
| **首次捕获 / 归档日期** | `2024-08-14`（来源：`live_malwarebazaar`） |
| **实测样本大小** | `7,931` 字节 |
| **本地落盘路径（永久留存）** | [92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e.htm](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/92f42c59dadb7965/92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e.htm) |
| **本地归档路径** | [92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e.zip) |
| **父级事件档案** | [[[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼]] |

## 2. 核心发现摘要

针对瑞士苏黎世知名律所合伙人精准定向投递的 7 KB 假 Excel 加密账单钓鱼页 `BLINV-67667466666.xlxs  (8).HtM`（`92f42c59`）。页面首行即硬编码受害者企业邮箱 `var assignDOCto = "urs[.]lustenberger@lgpartner[.]ch"`，利用 **Google Firebase Storage**（`firebasestorage[.]googleapis[.]com/v0/b/png-images-481bb[.]appspot[.]com/...`）托管 Excel 图标与模糊采购单背景图，通过 `ip-api[.]com/json` 采集受害者 IP 与地理信息，直接调用 **Telegram Bot API（`bot7197943662:...`）**实时推送窃得密码，并清空密码框弹出 3 秒报错提示实施二次核验。

## 3. 逆向与静态结构实证

- 高价值靶向鱼叉铁证：文件名借错拼双扩展名 `.xlxs  (8).HtM` 伪造提单发票（BLINV），页面顶部变量 `assignDOCto` 精准锁定瑞士律师事务所目标邮箱，并引导“Protected File Sign In”。
- 双云白域基础设施滥用：视觉资源托管在 Google Firebase Storage（`excellogo.png`、`poimagebackground.jpg`），凭据直传 `api[.]telegram[.]org/bot7197943662:<REDACTED>/sendMessage`，连同 `ip-api[.]com/json` IP 画像全部走高信誉合法云域名，无需任何自建域名。
- 双次验真交互闭环：首次提交后脚本主动清空 `#password` 输入框并展示错误提示 3 秒，迫使受害者误以为手误再次输入真实密码，随后跳转至合法 `hxxps://live[.]com` 消除疑心。

## 4. 完整诱导与攻击链还原

以海运提单发票邮件向瑞士律所发送 `BLINV-*.xlxs (8).HtM` -> 浏览器打开展示 Firebase 托管的模糊 Excel 采购单与预填企业邮箱的登录弹窗 -> 受害者输入密码后同步附带地理位置直推攻击者 Telegram 频道 -> 伪造密码错误迫使二次确认并跳往 `live.com`。

## 5. 端侧四层防御可解决性映射（面向评审委员会）

- **可解决层级**：`SG`, `page-tagger`, `3B-Agent`
- **攻击面标签**：`Web-Credential-Phishing-Form`, `Web-Telegram-Bot-Exfil`, `Web-Firebase-Asset-Abuse`
- **诱导心理机制**：`targeted-swiss-lawfirm-prefill`, `fake-protected-excel-invoice-lure`, `double-password-error-verification`
- **对抗逃逸特征**：`firebase-storage-brand-hosting`, `telegram-bot-api-direct-exfil`, `ip-api-victim-enrichment`, `double-extension-xlxs-htm-spoof`
- **分层落地判定**：`SG` 将本地/网页 `<input type="password">` 页面内嵌 `api.telegram.org/bot*/sendMessage` 设为最高级绝对黑规则（正常商业登录页绝不会向 Telegram Bot 发送用户密码）；`page-tagger` 识别模糊 Excel 采购单遮罩 + 预填企业邮箱 + 首次提交清空密码框的经典双验模式；`3B-Agent` 零误报拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — HTML 明文含预填账号、password 表单与 Telegram Bot 回传端点，静态层可完整提取，含 SG。
- **落盘二进制精确校验**：`SHA-256 = 92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/92f42c59dadb7965/92f42c59dadb796558920c6342f74b448e1deb257296cd1ae654a3165cfe689e.htm)

**实证复核摘要**：该页为定向瑞士律所的凭证钓鱼仿页，借 Firebase 图床托管背景素材、Telegram Bot 实时回传所窃凭据；7,931 字节全文可读，静态可完整解出。

**本地磁盘实测证据锚点**：
- 首段脚本硬编码预填 `urs.lustenberger@lgpartner.ch`，配合标题 `Protected File Sign In` 的加密 Excel 话术
- 回传链为 hxxps://api[.]telegram[.]org/bot719794…/sendMessage，并以 hxxp://ip-api[.]com/json 补充受害者地理信息
<!-- CLAUDE_AUDIT_END -->
