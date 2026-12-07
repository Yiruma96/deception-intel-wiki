---
title: "[sample] WebPhish_MIMEB64_CircleKDEHOGA_01bba66a（2026-07 MIME Base64封装德语CircleK车队卡与DEHOGA协会会费账单钓鱼HTML）"
category: 密码框诱导
platform: Web
family: MIME-Base64-InvoicePhish
sha256: 01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\01bba66a32b0e4d4\\01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-07-02"
attack_surface: ["email_attachment_invoice_phish"]
coercion_mechanisms: ["dehoga_bayern_official_letter_lure", "circlek_fleet_card_filename_bait"]
evasion_techniques: ["mime_octet_stream_base64_wrapping", "html_attachment_content_type_spoof"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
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
# [sample] WebPhish_MIMEB64_CircleKDEHOGA_01bba66a（2026-07 MIME Base64封装德语CircleK车队卡与DEHOGA协会会费账单钓鱼HTML）

> **一句话画像**：2026-07-02 捕获的 MIME `Content-Transfer-Encoding: base64` 原始附件钓鱼样本 `CircleK_Fleet_Card_20250430_FACPJ982004695_.html`：解码后呈现巴伐利亚酒店餐饮协会（DEHOGA Bayern）会员编号 `1167138` 的真实会费通知，账单链接指向非关联外域 `mrwes[.]com/?u=6hnlwo7tmrfhs5k6gtor6yy` 窃取财务凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `MIME-Base64-InvoicePhish` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `CircleK_Fleet_Card_20250430_FACPJ982004695_.html` / `2026-07-02` / `11,065` 字节 |
| 本地解包实体路径 | [01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/01bba66a32b0e4d4/01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\01bba66a32b0e4d4\01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **文件名与内文双商业场景拼装**：外层文件名伪装 CircleK 企业油卡对账单，Base64 内文套用被窃 DEHOGA 协会正式缴费单并绑定专属 23 位追踪码。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_mime_base64_email_attachment_phish`
  - 诱导/胁迫机制：`stolen_dehoga_bayern_membership_invoice_lure, circlek_fleet_card_filename_bait`
  - 规避与对抗特征：`raw_mime_octet_stream_base64_html_wrapping, per_victim_23char_tracking_token_redirect`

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
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 实测 ground_truth 中 has_pwd_input 为 false，解码后的头部与尾部均无密码输入框或登录表单，SG 所依赖的静态密码框特征因此缺失，应剔除 SG 层。
- **落盘二进制精确校验**：`SHA-256 = 01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/01bba66a32b0e4d4/01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.html)

**实证复核摘要**：实样为 11,065 字节的原始 MIME 邮件：以 Content-Type: application/octet-stream 声明、base64 传输编码包裹一个名为 CircleK_Fleet_Card_20250430_FACPJ982004695_[.]html 的 HTML 附件，属邮件网关绕检的典型投递形态，且附件名（车队卡）与解码内容（DEHOGA Bayern 协会信件）存在诱饵错配。base64 解码头部为 UTF-8 HTML，尾部为德语协会信件，唯一可见外链为官方 hxxps://www[.]dehoga-bayern[.]de/，未出现密码框（has_pwd_input:false）。原报告所指 mrwes[.]com 跳转与每受害者跟踪令牌在 ground_truth 中无任何字节支撑，应作为未证实 IOC 剔除。静态边界说明：解码 HTML 中部（付款链接/表单主体）未在取证 JSON 中呈现，无法对凭据采集终点作实证判定，本次可确认的仅为发票信件钓鱼诱饵与 base64 封装投递手法。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad 与磁盘文件一致，体积 11,065 字节，magic 头为 436f6e74656e742d（ASCII "Content-"），即原始 MIME 邮件本体。
- MIME 头声明 Content-Type: application/octet-stream、Content-Transfer-Encoding: base64、Content-Disposition: attachment，附件名为 CircleK_Fleet_Card_20250430_FACPJ982004695_[.]html，构成 base64 包裹 HTML 附件的投递形态。
- base64 解码尾部为德语 DEHOGA Bayern 信件文本，指向 hxxps://www[.]dehoga-bayern[.]de/；ground_truth urls 为空且 has_pwd_input:false，未见 MD 所述外部凭据采集域名与密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 断言账单链接指向 mrwes[.]com/?u=6hnlwo7tmrfhs5k6gtor6yy 且带每受害者 23 字符跟踪令牌，但 ground_truth 的 urls 为空数组，解码可见的唯一外链为官方 hxxps://www[.]dehoga-bayern[.]de/，该跳转域名与令牌无法在实测字节中验证。
- 原 MD 定性为窃取财务凭据，但 ground_truth 明确 has_pwd_input:false，解码头部与尾部亦无密码框/表单字节，凭据采集环节属未获实证的推断，不应作为已证行为写入。
- 原 MD 归入「密码框诱导」，但实样无假密码弹窗或网页登录框，仅为 base64 封装的 HTML 发票信件诱饵；且实样本体是原始 MIME 邮件（magic 头 Content-），而非纯 HTML 文件，平台描述需按邮件+MIME 载体修正。
<!-- CLAUDE_AUDIT_END -->
