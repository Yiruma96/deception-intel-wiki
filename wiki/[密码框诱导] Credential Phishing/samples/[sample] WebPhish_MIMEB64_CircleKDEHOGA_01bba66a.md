---
title: "[sample] WebPhish_MIMEB64_CircleKDEHOGA_01bba66a（2026-07 MIME Base64封装德语CircleK车队卡与DEHOGA协会会费账单钓鱼HTML）"
category: 密码框诱导
platform: Web/HTML
family: MIME-Base64-InvoicePhish
sha256: 01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\01bba66a32b0e4d4\01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\01bba66a32b0e4d4a09adb4c12336b234fe9d44a8858d9e3dd76c289089d78ad.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-07-02"
attack_surface:
  - web_mime_base64_email_attachment_phish
coercion_mechanisms:
  - stolen_dehoga_bayern_membership_invoice_lure
  - circlek_fleet_card_filename_bait
evasion_techniques:
  - raw_mime_octet_stream_base64_html_wrapping
  - per_victim_23char_tracking_token_redirect
solvable_layers:
  - page-tagger
  - 3B-Agent
  - HSDR
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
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
