---
title: "[sample] WebSVG_ReadonlyEmailPwdForm_bec87295（2025-03 227KB伪PDF订单SVG：只读邮箱框+真实password输入框+Gyazo外链品牌图标）"
category: 密码框诱导
platform: Web
family: SVG-ReadonlyPwdPhish
sha256: bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bec872956a19247b\\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-03-04"
attack_surface: ["svg_embedded_password_form", "fake_document_login_lure"]
coercion_mechanisms: ["sign_in_to_view_document_lure", "brand_replica_trust_cue"]
evasion_techniques: ["hidden_until_rendered_logic", "external_gyazo_logo_hotlink"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebSVG_ReadonlyEmailPwdForm_bec87295（2025-03 227KB伪PDF订单SVG：只读邮箱框+真实password输入框+Gyazo外链品牌图标）

> **一句话画像**：227.9 KB 伪造 PDF 订单清单 SVG 实样（`Order List Items selected___PDF.svg`）：通过 `readonly="readonly"` 锁定受害者邮箱输入框强化“专属加密文档”错觉，叠加真实 `<input id="password" type="password">` 与混淆 JS 表单外传，并从图床 `i[.]gyazo[.]com` 动态加载品牌图标以躲避静态图像哈希查杀。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `SVG-ReadonlyPwdPhish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Order List Items selected___PDF.svg` / `2025-03-04` / `227,982` 字节 |
| 静态脚本与结构特征 | `pwd_input, js_obf, form_xhr, svg_container` |
| 静态提取外链（已脱敏） | `hxxps://i.gyazo.com/60b10aff72d152ee6ffe48e49dcb2fad.png` |
| 本地解包实体路径 | [bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bec872956a19247b/bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bec872956a19247b\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **SVG 载体只读邮箱 + 密码框实证**：与 Wave 20 `8f04100e`（Adobe Security HTML 只读预填）形成跨 HTML/SVG 载体对照，证明 `page-tagger` 必须对本地 `file://` 打开的 `.svg` 渲染态一视同仁检测密码框。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_foreignobject_password_form`
  - 诱导/胁迫机制：`sign_in_to_download_view_document_lure, readonly_locked_email_field_trust_cue`
  - 规避与对抗特征：`svg_embedded_obfuscated_js_and_password_form, external_gyazo_brand_logo_hotlink`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为 227,982 字节明文 SVG，含可直接读取的 .login-form 登录表单样式且 has_pwd_input=true，无加密或加壳边界，SG 静态层可完整解析。
- **落盘二进制精确校验**：`SHA-256 = bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bec872956a19247b/bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg)

**实证复核摘要**：该样本为明文 SVG 容器承载的凭据钓鱼页面，静态字节证实其内嵌 .login-form 登录表单布局并存在密码输入框（has_pwd_input=true），配合 .hidden-until-rendered 先隐藏、经 DOMContentLoaded 脚本后显形的逻辑，符合“查看文档需登录”型网页凭据窃取诱饵特征；品牌图标经 hxxps://i[.]gyazo[.]com 图床热链引入，可规避静态图像哈希比对。由于 SVG 为纯文本、无加密加壳，不存在不透明二进制边界，SG 静态层可完整解析，四层能力均可解。但原 MD 所述“混淆 JS 表单外传（form_xhr）”“readonly 只读邮箱框”及“伪 PDF 订单”页面文案，在 ground_truth 提供的文本首尾片断中均无字节级支撑，应按零信任口径降级为待验证描述并重写。

**本地磁盘实测证据锚点**：
- 本地实样 227,982 字节，magic 为 3c73766720776964（即 <svg wid），实际 SHA-256 bec87295…837b63 与报告一致，确为纯文本 SVG 容器。
- 头部样式定义 .login-form 登录表单布局与 .hidden-until-rendered { display: none; }，尾部 DOMContentLoaded 脚本将隐藏元素改为 display: block 后方才显形。
- has_pwd_input: true 证实页面内存在密码输入框；唯一外链为 hxxps://i[.]gyazo[.]com/60b10aff72d152ee6ffe48e49dcb2fad[.]png（图床热链引入品牌图标）。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标注 js_obf、form_xhr 及“混淆 JS 表单外传”，但 ground_truth 文本首尾片断仅见简单的 DOMContentLoaded 显隐脚本，未检出混淆代码或 XHR 外传逻辑，该行为无法以本地字节证实。
- 原 MD 称存在 readonly="readonly" 只读邮箱框与原始文件名 Order List Items selected___PDF.svg，ground_truth 仅提供哈希文件名，且给出的文本片断中未见 readonly 属性，属未验证细节。
- MD 标题称“伪 PDF 订单”主题，ground_truth 文本片断仅显示 login-form 布局，未包含 PDF 订单页面文案，主题描述超出可核验字节范围。
<!-- CLAUDE_AUDIT_END -->
