---
type: sample-analysis
title: "Web 2026-07 冒充德国旅游社 Müller-Touristik 客户账单 MIME-Base64 钓鱼附件 Anhang_add619f1_0.html（Microsoft Word 15 VML 滤镜包裹实样）"
track: "密码框诱导"
platform: "Web"
family: "GermanTravel-Word15-HTMLPhish"
sha256: "3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928"
sample_date: "2026-07-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/3ee30b097c1fde37/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/3ee30b097c1fde37017b99603fc0000312cabfd646c6165c9e56de06b13b9928.zip"
parent_page: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
attack_surface: ["Email-MIME-Base64-HTML-Attachment", "Travel-Agency-Invoice-Phishing"]
coercion_mechanisms: ["german-travel-agency-group-booking-invoice-lure"]
evasion_techniques: ["raw-mime-octet-stream-base64-html", "msword15-filtered-vml-html-camouflage"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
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
