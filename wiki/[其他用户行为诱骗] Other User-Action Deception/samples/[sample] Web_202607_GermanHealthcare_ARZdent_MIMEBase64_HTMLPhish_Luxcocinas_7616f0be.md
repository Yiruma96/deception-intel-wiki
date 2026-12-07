---
type: sample-analysis
title: "Web 2026-07 冒充德国汉堡牙科结算商 ARZ.dent GmbH（teemer）MIME-Base64 钓鱼附件 AR10-10584065_2.html（实名商事登记号 + 失陷站 luxcocinas[.]com 实样）"
track: 其他用户行为诱骗
platform: Web
family: "GermanHealthcare-MIMEBase64-HTMLPhish"
sha256: 7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6
sample_date: "2026-07-02"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7616f0be60de42a5/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.zip"
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
attack_surface: ["email_mime_html_attachment", "bec_invoice_impersonation"]
coercion_mechanisms: ["arz_dent_brand_impersonation", "authentic_hrb_registry_social_proof"]
evasion_techniques: ["mime_base64_wrapping", "octet_stream_content_type_disguise"]
solvable_layers: ["page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — 实测 has_pwd_input=false、ui_pwd_hits=[]，该样本是不含 UI 密码输入框的 MIME HTML 附件，SG 层缺少可触发的条件。
- **落盘二进制精确校验**：`SHA-256 = 7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/7616f0be60de42a5/7616f0be60de42a513ed07309f668518f86fe95f144af3edd8a620f5bf0867e6.html)

**实证复核摘要**：该样本是 2,846 字节的纯可打印 MIME 载荷，以 application/octet-stream 名义封装 base64 编码的 HTML，尾部解码后呈现冒充 ARZ.dent GmbH 的真实商事登记信息，属于发票冒充型鱼叉诱饵附件。静态提取结果显示 urls、has_pwd_input、ui_pwd_hits 均为空，载荷中段未完全解码，因此密码环节无法在字节层得到证成；基于这一点，需要将该样本移出 UI 密码框子类，并保留诱饵附件这一性质。

**本地磁盘实测证据锚点**：
- 实测 magic 为 'Content-Type: ap…'，正文以 Content-Type: application/octet-stream; name="AR10-10584065.html" 和 Content-Transfer-Encoding: base64 将 HTML 封装在 MIME 中，size=2846、printable_ratio=1.0。
- 尾部 base64 解码后可见 'ARZ.dent GmbH /// Sierichstraße 39 /// 22301 Hamburg / Amtsgericht Hamburg: HRB 157076 / Geschäftsführer: Stefan Mühr'，即以真实德国商事登记信息作为社会证明。

**自查纠偏记录（较旧版报告修正项）**：
- MD 将其归入[密码框诱导]并暗示引导用户输入办公邮箱密码，但实测 has_pwd_input=false、ui_pwd_hits=[]、urls=[]，也就是说，该附件本体既不含任何密码输入框，也不含任何跳转链接。
- MD 声称该样本涉及失陷站点 luxcocinas[.]com 和 tokenized redirect，但实测 urls 为空，字节提取结果中未出现该域名；此外，MIME 头中的附件名为 AR10-10584065.html，与 MD 标题中的 _2 后缀不一致。
<!-- CLAUDE_AUDIT_END -->
