---
type: sample-analysis
title: "Web 2026-07 冒充德国汉堡牙科结算商 ARZ.dent GmbH（teemer）MIME-Base64 钓鱼附件 AR10-10584065_2.html（实名商事登记号 + 失陷站 luxcocinas[.]com 实样）"
track: "密码框诱导"
platform: "Web"
family: "GermanHealthcare-MIMEBase64-HTMLPhish"
sha256: "7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6"
sample_date: "2026-07-02"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7616f0be60de42a5/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.zip"
parent_page: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
attack_surface: ["Email-MIME-Base64-HTML-Attachment", "BEC-SupplyChain-Invoice-Impersonation"]
coercion_mechanisms: ["impersonated-german-healthcare-billing-firm-arzdent-lure"]
evasion_techniques: ["raw-mime-octet-stream-base64-html-wrapping", "authentic-german-impressum-hrb-social-proof", "compromised-site-tokenized-redirect"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
---

# Web 2026-07 冒充德国汉堡牙科结算商 ARZ.dent GmbH（teemer）MIME-Base64 钓鱼附件 AR10-10584065_2.html（实名商事登记号 + 失陷站 luxcocinas[.]com 实样）

> 归属主线：`密码框诱导` | 平台：`Web` | 家族：`GermanHealthcare-MIMEBase64-HTMLPhish` | 关联事件页：[[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6` |
| **归档 SHA-256（MalwareBazaar）** | `7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6` |
| **原始样本名 / 格式 / 体积** | `AR10-10584065_2.html` / `html` / `2,846` bytes |
| **捕获时间 / 家族标签** | `2026-07-02` / `GermanHealthcare-MIMEBase64-HTMLPhish` |
| **本地解压样本路径（永久留存）** | [7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/7616f0be60de42a5/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.html) |
| **本地原始加密归档（永久留存）** | [7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-07-02 捕获的精准冒充德国汉堡真实医疗牙科结算服务商 **`teemer / ARZ.dent GmbH`** 的 MIME-Base64 钓鱼 HTML 附件 **`AR10-10584065_2.html`**（2,846 字节）。与通用账单不同，该样本完整盗用了真实企业的法定德国商事页脚（`ARZ.dent GmbH /// Sierichstraße 39 /// 22301 Hamburg / Amtsgericht Hamburg: HRB 157076 / Geschäftsführer: Stefan Mühr`）以利用德语区用户对正规 Impressum 工商信息的高度信任，却将账单 `Rechnung 32314718` 的查看链接暗中指向被入侵橱柜公司域名 **`hxxps://luxcocinas[.]com/?u=qhergdzlfiubwkow73y3w4i`**，直观展示“真实公司身份背书 + 失陷第三方站令牌跳转”的 B2B 凭据钓鱼模式。

### 实测字节级取证证据
- 盗用真实德国商事页脚与跨行业跳转域铁证：解码见 `Rechnung 32314718`、`ARZ.dent GmbH`、`HRB 157076`、`info@teemer[.]de`，恶意链接指向 `hxxps://luxcocinas[.]com/?u=qhergdzlfiubwkow73y3w4i`。

## 3. 端到端诱骗与执行链条

假冒德国医疗结算商发送带完整工商页脚的 HTML 账单附件 -> 借真实企业身份消除财务人员戒心 -> 点击账单链接跳转失陷第三方域名 `?u=` 分流进入高仿凭据登录页或载荷下载。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, 3B-Agent`
- **分层检出与防御落地**：`SG` 与 `3B-Agent` 对邮件/本地 HTML 校验“落款品牌域名（`teemer.de`）与实际超链接主机（`luxcocinas.com/?u=`）”的跨实体不一致，零误报拦截此类高仿 B2B 账单钓鱼。
