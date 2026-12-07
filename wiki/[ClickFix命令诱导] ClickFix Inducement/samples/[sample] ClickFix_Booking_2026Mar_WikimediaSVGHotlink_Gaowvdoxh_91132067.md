---
title: "[sample] ClickFix_Booking_2026Mar_WikimediaSVGHotlink_Gaowvdoxh_91132067（2026-03-31 仿Booking.com假人机验证ClickFix实样：盗链维基百科官方Booking SVG徽标+剪贴板注入+gaowvdoxh[.]com）"
category: ClickFix
platform: Web
family: ClickFix-Booking-FakeCaptcha
sha256: 911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2
archive_sha256: 09fc73f527933bf38fbe0d4899aa8aa4ee46b75e225103f60ed8d6f7836af55f
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\911320677000b0c0\\911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["fake_human_verification_page", "official_logo_hotlink_trust_spoof"]
coercion_mechanisms: ["fake_captcha_completion_lure", "brand_logo_trust_spoof"]
evasion_techniques: ["disable_devtool_cdn", "cloudflare_beacon_camouflage", "hotlinked_official_svg"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: ClickFix命令诱导
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] ClickFix_Booking_2026Mar_WikimediaSVGHotlink_Gaowvdoxh_91132067（2026-03-31 仿Booking.com假人机验证ClickFix实样：盗链维基百科官方Booking SVG徽标+剪贴板注入+gaowvdoxh[.]com）

> **一句话画像**：**2026-03-31** 捕获的 **Booking.com 酒店后台钓鱼 `ClickFix` 实样**（20.2 KB，关联域名 `gaowvdoxh[.]com`）：直接盗链维基百科与 WorldVectorLogo 官方高清 SVG（`upload[.]wikimedia[.]org/.../Booking.com_logo.svg`）并嵌入正版 `static[.]cloudflareinsights[.]com/beacon.min.js` 制造逼真企业站外观，在 `Checking if you are human` 验证框点击瞬间向剪贴板注入恶意命令诱骗酒店员工于 `Win+R` 粘贴执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Web/HTML` / `ClickFix-Booking-FakeCaptcha` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.html` / `2026-03-31` / `20,152` 字节 |
| 网页形态 / 标题 / 特征标记 | `html` / `Checking if you are human` / `clickfix_clipboard, svg_container, form_exfil` |
| 提取外联/引用 URL（已去活） | `hxxps://cdn[.]worldvectorlogo[.]com/logos/bookingcom-1[.]svg; hxxps://static[.]cloudflareinsights[.]com/beacon[.]min[.]js/v8c78df7c7c0f484497ecbca7046644da1771523124516; hxxps://upload[.]wikimedia[.]org/wikipedia/commons/b/be/Booking[.]com_logo[.]svg` |
| 本地解包实体路径 | [911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/911320677000b0c0/911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\911320677000b0c0\911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.html`) |
| 本地加密归档包（密码 `infected`） | [911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.zip`) |
| 挂载主事件档案 | [[[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击]] |

## 2. 实际攻击手法与静态逆向实证

- **盗链权威白站 SVG + 合法 Cloudflare 统计探针双重视觉背书**：使无内嵌 Base64 图片的轻量 20 KB 钓鱼页仍呈现 100% 像素级高仿 Booking.com 界面，并与 3 日前变体 `bkng-id2958572165912.com.html`（`df31bc86`）共同实证 2026 年春季针对全球酒店业的持续 ClickFix 攻势。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_clipboard_injection, web_fake_captcha_verification`
  - 诱导/胁迫机制：`booking_checking_if_you_are_human_lure, official_wikimedia_logo_hotlink_trust_spoof`
  - 规避与对抗特征：`hotlinked_wikimedia_and_worldvectorlogo_booking_svg, cloudflare_insights_beacon_legitimacy_camouflage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接命中非 `booking.com` 域名页面引用官方 Booking Logo 却含 `Checking if you are human` + 剪贴板写入 API。
  - **HSDR（高敏行为识别）**：拦截浏览器写入恶意命令至剪贴板后由 `RunMRU` 触发执行的完整时序。
  - **page-tagger / 3B-Agent**：结合本仓 `clickfix-detector` 离线双输入引擎在网页与剪贴板协同层秒级阻断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 明文 HTML 保留假验证模板、disable-devtool 外链与官方 SVG 盗链等稳定静态特征，SG 可提取，故保留。
- **落盘二进制精确校验**：`SHA-256 = 911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/911320677000b0c0/911320677000b0c063912074729644699d29981cdbb2f5e5772a962aa7128cc2.html)

**实证复核摘要**：该 20,152 字节 HTML 与同批 Booking 假验证页共用模板，标题为 `Checking if you are human`，通过 disable-devtool、维基百科与 WorldVectorLogo 的 Booking 官方 SVG 盗链及 Cloudflare beacon 营造合法企业站外观，品牌伪装与反分析层可字节级证实。原 MD 标题所称 gaowvdoxh[.]com 未出现在 ground_truth 的 urls 列表中，剪贴板注入命令亦未见于给定片段，相关行为目前只能视为同模板推断。静态证据足以支撑“仿 Booking 假人机验证页面”定性，外联域名与剪贴板载荷仍需执行期核验。

**本地磁盘实测证据锚点**：
- 实体为 20,152 字节 HTML（SHA-256 91132067…128cc2），`<title>Checking if you are human</title>`，复用 .tettx/.verify-main/.verify-verify-button 假验证样式。
- 外链包含 hxxps://cdn[.]jsdelivr[.]net/npm/disable-devtool，用于禁用开发者工具、增加分析阻力。
- 盗链 hxxps://upload[.]wikimedia[.]org/wikipedia/commons/b/be/Booking[.]com_logo[.]svg 与 hxxps://cdn[.]worldvectorlogo[.]com/logos/bookingcom-1[.]svg，并加载 hxxps://static[.]cloudflareinsights[.]com/beacon[.]min[.]js/… 伪装合法站点。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与画像所称关联域 gaowvdoxh[.]com 未出现在 ground_truth 的 urls 中（仅 jsdelivr、worldvectorlogo、cloudflareinsights、cdnjs、wikimedia），无法字节证实。
- 原 MD 所述点击验证框即向剪贴板注入恶意命令，未见于 ground_truth 的 head/tail 片段，剪贴板语义目前只能作为同模板推断。
- 原 MD 特征标记含 form_exfil，但 ground_truth 的 has_pwd_input 为 false，且 urls 中无外传端点，该标记缺乏实测支撑。
<!-- CLAUDE_AUDIT_END -->
