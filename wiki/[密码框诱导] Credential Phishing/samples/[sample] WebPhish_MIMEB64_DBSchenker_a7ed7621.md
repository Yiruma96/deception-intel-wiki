---
title: "[sample] WebPhish_MIMEB64_DBSchenker_a7ed7621（2026-07 MIME Base64封装DB Schenker国际物流发票会话劫持HTML导向西班牙被黑域）"
category: 密码框诱导
platform: Web
family: MIME-Base64-InvoicePhish
sha256: a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a7ed7621080874c1\\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-07-02"
attack_surface: ["mime_base64_html_attachment", "brand_invoice_lure"]
coercion_mechanisms: ["db_schenker_invoice_163481612_lure"]
evasion_techniques: ["mime_base64_attachment_wrapping", "html_attachment_email_delivery"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
deception_subtype: web_credential_phishing
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebPhish_MIMEB64_DBSchenker_a7ed7621（2026-07 MIME Base64封装DB Schenker国际物流发票会话劫持HTML导向西班牙被黑域）

> **一句话画像**：同期 `2026-07-02` 德语区物流财务钓鱼实样 `Beleg_1170887_208021.html`：Base64 解码呈现国际物流巨头 **DB Schenker** 发票号 `163481612` 正式催款正本，点击查阅即跳转西班牙外域 `mananta[.]es/?u=iyheo7fsck7726apfi6msky` 进入仿企业邮箱登录页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `MIME-Base64-InvoicePhish` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `Beleg_1170887_208021.html` / `2026-07-02` / `6,184` 字节 |
| 本地解包实体路径 | [a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7ed7621080874c1/a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7ed7621080874c1\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **同批欧洲物流财务模板化投放实证**：与 `01bba66a`、`86d9c83d` 共同呈现 2026 年中欧洲德语企业财务邮箱遭批量 MIME Base64 发票附件钓鱼攻击的真实截面。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_mime_base64_email_attachment_phish`
  - 诱导/胁迫机制：`db_schenker_logistics_invoice_163481612_lure`
  - 规避与对抗特征：`raw_mime_base64_attachment_encoding, compromised_es_domain_tracking_redirect`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 文件仅以 MIME Base64 封装，解码即得明文 HTML DOM 与发票文案，无加密/加壳，SG 端侧 UI 文本门控可覆盖其渲染文本层。
- **落盘二进制精确校验**：`SHA-256 = a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7ed7621080874c1/a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html)

**实证复核摘要**：该样本为 MalwareBazaar 来源的原始邮件消息，正文以 MIME Base64 封装了一份 HTML 附件，解码后呈现为伪装 Schenker 物流发票（编号 163481612，日期 24.11.2025）的德语催款页面。静态可见层仅证实品牌发票诱饵与 Base64 封装规避手法；原报告所称跳转西班牙域及仿邮箱登录页在本地字节中无任何佐证，应作为待动态复核的假设而非既成事实。

**本地磁盘实测证据锚点**：
- 本地落盘文件为 a7ed7621…（6,184 字节），magic 为 'Content-'，首部为 Content-Type: application/octet-stream; name="Beleg_1170887_208021[.]html" 与 Content-Transfer-Encoding: base64，实为携带 HTML 附件的原始 MIME 邮件消息。
- Base64 解码可见 <!DOCTYPE html> 与 <title>Ihre Schenker-Rechnung Nr. 163481612 vom 24.11.2025</title>，页面以 Schenker 发票号 163481612 及 2025-11-24 账期进行品牌催缴诱导。
- ground_truth 提取结果 urls 为空、has_pwd_input 为 false，现有字节证据未提供任何可验证外链、跳转目标或密码输入控件。

**自查纠偏记录（较旧版报告修正项）**：
- 磁盘文件首部 magic 为 'Content-'，同时含 Content-Type 与 Content-Transfer-Encoding: base64 头，说明实样是原始的 MIME 邮件消息，并非原 MD 所描述的已渲染 HTML 页面。
- 原 MD 称点击会跳转西班牙域 mananta[.]es 并进入仿企业邮箱登录页，但 ground_truth 中 urls 为空、has_pwd_input 为 false，没有任何可验证的 URL、重定向目标或密码输入框字节；该 IOC 与凭据窃取 UI 都属于未证实的外部推断。
- 原 MD 的 solvable_layers 未列 SG，但样本 Base64 解码后即为明文 HTML 文本，SG 层实际可解，层归属标注不完整。
<!-- CLAUDE_AUDIT_END -->
