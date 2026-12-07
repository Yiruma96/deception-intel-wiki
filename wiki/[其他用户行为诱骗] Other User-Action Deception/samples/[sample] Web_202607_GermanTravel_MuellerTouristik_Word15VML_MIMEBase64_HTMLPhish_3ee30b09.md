---
type: sample-analysis
title: "Web 2026-07 冒充德国旅游社 Müller-Touristik 客户账单 MIME-Base64 钓鱼附件 Anhang_add619f1_0.html（Microsoft Word 15 VML 滤镜包裹实样）"
track: 其他用户行为诱骗
platform: Web
family: "GermanTravel-Word15-HTMLPhish"
sha256: 3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928
sample_date: "2026-07-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3ee30b097c1fde37/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["email-mime-attachment", "invoice-lure-document"]
coercion_mechanisms: ["impersonated-travel-agency", "invoice-cvv-payment-lure"]
evasion_techniques: ["mime-base64-html-wrapping", "word15-filtered-html-disguise"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# Web 2026-07 冒充德国旅游社 Müller-Touristik 客户账单 MIME-Base64 钓鱼附件 Anhang_add619f1_0.html（Microsoft Word 15 VML 滤镜包裹实样）

> 归属主线：`密码框诱导` | 平台：`Web` | 家族：`GermanTravel-Word15-HTMLPhish` | 关联事件页：[[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928` |
| **归档 SHA-256（MalwareBazaar）** | `3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928` |
| **原始样本名 / 格式 / 体积** | `Anhang_add619f1_0.html` / `html` / `9,951` bytes |
| **捕获时间 / 家族标签** | `2026-07-02` / `GermanTravel-Word15-HTMLPhish` |
| **本地解压样本路径（永久留存）** | [3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/3ee30b097c1fde37/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.html) |
| **本地原始加密归档（永久留存）** | [3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-07-02 捕获的针对欧洲商旅出行场景的德语 MIME-Base64 钓鱼 HTML 附件 **`Anhang_add619f1_0.html`**（9,951 字节）。解码内层 HTML 可见其刻意保留了 `Microsoft Word 15 (filtered medium)` 导出模板的完整 VML/Office 命名空间头部（`xmlns:v='urn:schemas-microsoft-com:vml'`），以极其逼真的团队旅游结算单标题 **`Kundenrechnung – Müller-Touristik – Rechnung Nr. 2620424/5 Gruppe Bohne`** 伪装成正规 Word 导出账单，诱导受害者点击进入仿冒登录或账单核验页套取企业邮箱凭据。

### 实测字节级取证证据
- Word 15 VML 伪装 + 旅游账单解码实证：`Content-Type: application/octet-stream; name=Anhang_add619f1_0[.]html`，Base64 解码见 `Microsoft Word 15 (filtered medium)` 与 `<title>Kundenrechnung – Müller-Touristik – Rechnung Nr. 2620424/5 Gruppe Bohne</title>`。

## 3. 端到端诱骗与执行链条

以德语旅行社团费结算单附件穿透邮箱扫描 -> 本地打开高度逼真的 Word 样式 HTML -> 诱导点击查看详单跳转至凭据收割页。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`SG` 针对 `application/octet-stream` Base64 HTML 解码后核验发件品牌与外链域一致性；`page-tagger` 识别落地高仿登录表单实时拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — 含社工诱骗要素：明文可解析出冒充 Müller-Touristik 的账单文本与 CVV 关键词，但无 URL、无密码框，SG 只能依据内容层诱骗特征，无法验证交互式凭据采集。
- **落盘二进制精确校验**：`SHA-256 = 3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3ee30b097c1fde37/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.html)

**实证复核摘要**：经字节核验，该样本是 MIME/Base64 包裹的 Word 15 导出 HTML 账单诱饵，冒充德国旅行社 Müller-Touristik，并在文本中提及 CVV；但静态层中无 URL、无密码输入框、无可执行载荷，因此“密码框诱导”的凭据采集环节无法在样本内证实。建议将其改归为无 UI 密码框的投递诱饵子轨，同时注意：Base64 内容层与渲染交互尚未经过动态验证，存在静态边界。

**本地磁盘实测证据锚点**：
- 样本为 9,951 字节、printable_ratio=1.0 的纯文本 MIME，头部为 Content-Type: application/octet-stream 与 Content-Transfer-Encoding: base64；Base64 解码后可见 Microsoft Word 15 (filtered medium) 导出的 HTML（含 vml/office 命名空间）。
- 解码后的正文尾部出现“Müller-Touristik GmbH & Co. KG”旅社团名，ui_pwd_hits 仅含 cvv，且 urls=[]、has_pwd_input=false，无外联链接与密码输入控件。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将该样本归入“密码框诱导”，但 ground_truth 显示 has_pwd_input=false、urls=[]，仅命中关键词 cvv，样本内既没有密码输入框，也没有外联 URL，因此网页凭据钓鱼环节无法证实。
- MD 所称 family/VML 包裹与字节层一致，表现为 Word 15 filtered medium 与 VML 命名空间；但 MD 所指的“HTMLPhish”诱导交互并未出现在静态可见内容中。
<!-- CLAUDE_AUDIT_END -->
