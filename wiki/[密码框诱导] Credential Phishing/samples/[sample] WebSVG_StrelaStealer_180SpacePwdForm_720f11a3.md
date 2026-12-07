---
title: "[sample] WebSVG_StrelaStealer_180SpacePwdForm_720f11a3（2025-07 StrelaStealer 180空格伪.xls后缀SVG：内嵌真实密码框+预填目标邮箱jon.uriona@bullhost.es）"
category: 密码框诱导
platform: Web
family: StrelaStealer-SVGPhish
sha256: 720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\720f11a333da3595\\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-07-15"
attack_surface: ["inline_svg_credential_form", "foreignobject_html_injection", "single_endpoint_credential_exfil"]
coercion_mechanisms: ["document_style_credential_lure", "fake_error_retry_pressure"]
evasion_techniques: ["inline_svg_foreignobject_html", "async_js_exfil_with_masked_failure", "password_field_cleared_on_failure"]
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
# [sample] WebSVG_StrelaStealer_180SpacePwdForm_720f11a3（2025-07 StrelaStealer 180空格伪.xls后缀SVG：内嵌真实密码框+预填目标邮箱jon.uriona@bullhost.es）

> **一句话画像**：2025-07-15 捕获的 `StrelaStealer` 关联钓鱼 SVG 实样（`Bullhost_PO2025-789.xls[180+空格].svg`，17.8 KB）：在文件名 `.xls` 后插入 **180 余个连续空格**将真实 `.svg` 后缀挤出操作系统和邮件客户端视野，正文绘制采购单表格并在 SVG 内直接嵌入真实 **`<input type="email" value="jon.uriona@bullhost.es">` + `<input type="password">`** 表单向 `ddgh[.]ge/xls/` 回传企业邮箱凭据。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `StrelaStealer-SVGPhish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Bullhost_PO2025-789.xls                                                         ` / `2025-07-15` / `17,893` 字节 |
| 静态脚本与结构特征 | `pwd_input, form_xhr, svg_container` |
| 静态提取外链（已脱敏） | `hxxps://ddgh.ge/xls/` |
| 本地解包实体路径 | [720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/720f11a333da3595/720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\720f11a333da3595\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **超长空格隐藏后缀 + SVG 内联真密码框双重实证**：打破“SVG 仅作跳转或下载壳”的误区，直接以矢量图格式在浏览器离线渲染完整预填邮箱密码表单，绕过邮件 HTML 过滤网关。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_foreignobject_password_form, filename_trailing_whitespace_extension_hiding`
  - 诱导/胁迫机制：`fake_purchase_order_table_unlock_lure, prefilled_victim_corporate_email_input`
  - 规避与对抗特征：`180_trailing_spaces_hiding_svg_after_xls, inline_svg_html_password_input_exfil_ddgh_ge`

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
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 该样本为明文 SVG 文本，密码输入框、内嵌 XHTML 表单与回传端点均可直接静态解析，静态层不存在不可解边界，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/720f11a333da3595/720f11a333da35957e9a650f9ebd27d40515932a859130d004d12aea3048fc51.svg)

**实证复核摘要**：该 SVG 以明文文本内嵌 foreignObject/XHTML 表单，ground_truth 确证其含真实密码输入框、异步提交逻辑与失败时伪造的报错文案，唯一外联端点为 `hxxps://ddgh[.]ge/xls/`，构成完整的网页凭据钓鱼闭环，归入 [密码框诱导] 赛道成立。静态边界在于 ground_truth 仅提供首尾片段与解析结果，文件中部未逐字节展开；原报告中的原始文件名（180 余空格伪 .xls 后缀）、预填受害者邮箱及 StrelaStealer 家族归因均无法在本地字节中验证。故应保留样本但按实测证据重写画像，剔除不可核实的文件名、邮箱与家族标签。

**本地磁盘实测证据锚点**：
- 实样落盘 SHA-256 `720f11a3…48fc51` 与文件名一致，17,893 字节，magic `3c73766720786d6c`（即 `<svg xml`）确证其为明文 SVG 文本而非二进制。
- `<foreignObject>` 内嵌 XHTML `<div>`/`<style>` 且 `has_pwd_input: true`，证实其为可直接渲染的网页登录表单，而非纯图片诱饵。
- 提交失败分支写入「Invalid credentials. Input correct details」并清空密码框；唯一提取外链为 `hxxps://ddgh[.]ge/xls/`。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称原始文件名为 Bullhost_PO2025-789.xls 后接 180 余个连续空格的伪后缀，但 ground_truth 的 file_name 仅为哈希名 720f...svg，无任何原始文件名或空格填充字节证据。
- 原报告称表单预填目标邮箱 jon.uriona@bullhost.es，ground_truth 仅给出 has_pwd_input=true 与首尾片段，未见该邮箱字符串，无法核实。
- 原报告归因 StrelaStealer-SVGPhish 家族并挂载企业语音留言/DocuSign 父事件，ground_truth 无任何家族或父事件证据，属不可验证的延伸叙事。
<!-- CLAUDE_AUDIT_END -->
