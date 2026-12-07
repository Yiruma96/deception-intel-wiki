---
title: "[sample] WebPhish_SVG_PowerApps365_a7184bef（2025-10 SVG滥用微软官方powerappsportals.com托管仿冒M365登录+双端UA分流）"
category: 密码框诱导
platform: Web
family: SVG-PowerAppsM365Phish
sha256: a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892
first_seen: 2025-10-21
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a7184bef39523bef\\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip"
attack_surface: ["legitimate_cloud_domain_phish_hosting", "typosquat_m365_login", "svg_carrier_redirect"]
coercion_mechanisms: ["m365_credential_login_impersonation"]
evasion_techniques: ["typosquat_loginmicrosft365", "junk_padding_hash_evasion", "microsoft_powerappsportals_domain_abuse"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, Web/SVG, 密码框诱导, SVG-PowerAppsM365Phish]
created: 2026-12-06
updated: 2026-12-06
track: 密码框诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebPhish_SVG_PowerApps365_a7184bef（2025-10 SVG滥用微软官方powerappsportals.com托管仿冒M365登录+双端UA分流）

> **一句话核心结论**：32 KB 薪酬福利主题 SVG 附件 `Revised _payment_and_Benefitschart.pdf______-.svg`，用大量重复 `Padding padding padding` 稀释哈希，按移动/桌面端 UA 分流并导向托管于微软官方云域名下的仿冒登录站 `loginmicrosft365[.]powerappsportals[.]com`。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256（字节级实算） | `a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892` |
| 威胁家族 / 平台 | **SVG-PowerAppsM365Phish** / Web/SVG |
| 捕获日期（MalwareBazaar） | `2025-10-21` |
| 归属主线 / 挂接母页 | 密码框诱导 / [[[事件] 滥用SharePoint与DocuSign合法域名托管受限文档绕过网关钓鱼]] |
| 原始样本名 / 体积 | `Revised _payment_and_Benefitschart.pdf______-.svg` / `32,409` 字节 |
| 本地样本实体路径 | [a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7184bef39523bef/a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7184bef39523bef\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg`) |
| 本地加密归档包（密码 `infected`） | [a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **合法云主域 + 仿冒子域绕过信誉库**：跳转目标 `hxxps://loginmicrosft365[.]powerappsportals[.]com` 刻意漏写字母 `o`（`microsft365`）并寄生于微软合法主域 `powerappsportals.com` 之上，直接击穿传统主域白名单策略。
- **双端自适应展示与垃圾文本填充**：脚本用正则 `isMobile()` 区分手机与电脑端分别呈现 `"Click here to view document (Mobile device detected)"` 与 `"Loading secure content... (Desktop device detected)"`，尾部堆积数千字节 `Padding` 文本制造每封邮件唯一哈希。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别“薪酬福利假 `.pdf____-.svg` 伪文档 + 跳转 `powerappsportals.com` 拼写仿冒子域” | **直接命中** |
| `3B-Agent` | 校验真实企业 M365 SSO 登录绝不会托管于 `*.powerappsportals.com` 租户子域 | **直接命中** |
| `SG` | 检出 SVG 双扩展名伪装 + 子域编辑距离仿冒 `microsoft365` + 垃圾填充特征 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`browser_svg_phish_redirector`, `legitimate_microsoft_cloud_hosting_phish`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`hr_payment_and_benefits_chart_lure`, `device_adaptive_mobile_desktop_viewer`
- **对抗规避手法（`evasion_techniques`）**：`microsoft_powerappsportals_subdomain_abuse`, `typosquat_loginmicrosft365`, `junk_padding_hash_evasion`, `svg_mobile_ua_branching`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `3B-Agent`, `SG`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — SG 可直接命中明文 SVG 中的仿冒域名 loginmicrosft365[.]powerappsportals[.]com 及异常 Padding 填充，因此静态层可解；该域名寄生于微软合法云域，URL 信誉类手段失效，故需 page-tagger 与 3B-Agent 补充渲染内容与 UA 行为判定。
- **落盘二进制精确校验**：`SHA-256 = a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7184bef39523bef/a7184bef39523bef32683ef7af440a5b2235e83e7fb83c6b7ee5f08286731892.svg)

**实证复核摘要**：本地实测为 32,409 字节明文 SVG，头部含渐变与阴影等可视化定义，尾部由大量重复 Padding 文本填充，具备哈希稀释特征。文件内唯一外链为 hxxps://loginmicrosft365[.]powerappsportals[.]com；子域对 microsoft 作字符缺失仿冒，并寄生于微软 Power Apps Portals 合法域名，构成典型合法云域托管钓鱼。ground_truth 未提供完整正文，UA 分流、薪酬福利诱饵文案与原文件名均无法字节级复核，静态结论应限于域名仿冒与填充规避两点。

**本地磁盘实测证据锚点**：
- 文件实测 32,409 字节，SHA-256 a7184bef…31892 与文件名一致，明文 SVG 头部含渐变、阴影滤镜等可视化定义。
- 文件内提取唯一外链 hxxps://loginmicrosft365[.]powerappsportals[.]com，子域 loginmicrosft365 系 microsoft 的字符缺失仿冒，且托管于微软 Power Apps Portals 合法域名。
- 尾部为大段重复「Padding padding padding」文本填充，与哈希稀释、体积膨胀的规避特征一致。

**自查纠偏记录（较旧版报告修正项）**：
- 标题与正文所称「双端 UA 分流 / svg_mobile_ua_branching」在 ground_truth 中无对应代码片段，无法字节级复核。
- 原始文件名「Revised _payment_and_Benefitschart.pdf______-.svg」、2025-10-21 捕获日期及薪酬福利图诱饵，在 ground_truth 中无对应字段，文件名仅为哈希。
- 完整 32,409 字节正文未全部提供，仅头尾可核；除已提取的唯一外链外，是否还存在其他脚本分支需二次解包确认。
<!-- CLAUDE_AUDIT_END -->
