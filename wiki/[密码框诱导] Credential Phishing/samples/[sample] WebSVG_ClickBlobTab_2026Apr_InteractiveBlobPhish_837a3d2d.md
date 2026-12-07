---
title: "[sample] WebSVG_ClickBlobTab_2026Apr_InteractiveBlobPhish_837a3d2d（2026-04-13 1.04MB交互触发式SVG钓鱼载体：点击事件动态合成Blob text/html并window.open新标签页规避无头沙箱）"
category: 密码框诱导
platform: Web
family: SVG-ClickBlob-Phish
sha256: 837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644
archive_sha256: 33f174c4583bc4e3a3636ced083643a094d93eba76c5b3ada669ab512893b4df
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\837a3d2da109d988\\837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["client_side_blob_html_smuggling", "svg_data_attribute_payload_carrier", "zero_static_phishing_url"]
coercion_mechanisms: ["click_gated_content_reveal"]
evasion_techniques: ["blob_url_page_generation", "zero_static_phishing_url", "data_attribute_payload_obfuscation"]
solvable_layers: ["SG", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
deception_subtype: web_credential_phishing
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebSVG_ClickBlobTab_2026Apr_InteractiveBlobPhish_837a3d2d（2026-04-13 1.04MB交互触发式SVG钓鱼载体：点击事件动态合成Blob text/html并window.open新标签页规避无头沙箱）

> **一句话画像**：**2026-04-13** 捕获的 **1.04 MB 巨型交互式 SVG 钓鱼启动器**（`837a3d2da109`）：与自动跳转型 SVG 不同，该样本将全部钓鱼 HTML 加密封存于 `<![CDATA[` 数组，**仅在用户真实点击页面触发 `click` 事件时**才于客户端执行 `var blob = new Blob([html], {type:"text/html"}); var url = URL.createObjectURL(blob); window.open(url, "_blank")`，从而在无交互自动化沙箱中零外联、零 URL、零登录框，极大提高静态网关与被动爬虫漏报率。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `SVG-ClickBlob-Phish` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.bin` / `2026-04-13` / `1,039,684` 字节 |
| 文件形态 / 静态特征标记 | `svg` / `js_obfuscation, html_smuggling_blob, anti_analysis_cloak, svg_container, inline_brand_logo_b64` |
| 本地解包实体路径 | [837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/837a3d2da109d988/837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\837a3d2da109d988\837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.svg`) |
| 本地加密归档包（密码 `infected`） | [837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **点击门控 `blob:` 新标签页动态生成功法**：源码尾部逐字实证 `addEventListener("click", function(e) { e.stopPropagation(); var blob = new Blob([html], {type:"text/html"}); var url = URL.createObjectURL(blob); window.open(url, "_blank"); })`，新开的钓鱼页地址栏显示 `blob:null/...` 而非恶意域名，同时绕过 URL 黑名单与无点击沙箱。
- **1.04 MB 完整自包含内嵌图片与品牌资源**：不依赖外部 CDN 加载银行/DHL/HSBC 图标，断网或隔离沙箱下仍可渲染高仿钓鱼界面。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_click_triggered_blob_phishing, browser_blob_url_credential_page`
  - 诱导/胁迫机制：`interactive_click_to_view_document_lure`
  - 规避与对抗特征：`click_gated_blob_text_html_window_open, 1_04mb_cdata_encrypted_payload_svg, zero_static_phishing_url_evasion`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：直接检出 `.svg` 文件内含 `new Blob(..., {type:"text/html"})` + `URL.createObjectURL` + `window.open` 的高危三联原语（正常矢量图片绝不存在此类脚本）。
  - **page-tagger / 3B-Agent**：端侧浏览器插件/页面打标模块重点监控地址栏为 `blob:` 或 `data:` 协议且包含密码输入框与知名品牌 Logo 的高危页面，不受 URL 黑名单盲区限制。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, 3B-Agent` — SG 虽无静态 URL 可命中，但仍可依据 SVG 内 Blob、URL.createObjectURL、window.open 与超长 data-* 属性做静态启发式判定，因此保留 SG；最终页面只在运行时生成，需 page-tagger 与 3B-Agent 在交互后补充识别。
- **落盘二进制精确校验**：`SHA-256 = 837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/837a3d2da109d988/837a3d2da109d9889fd481898f042f5d67664b83185d15a01a6f95799c8d3644.svg)

**实证复核摘要**：本地实测为 1,039,684 字节 SVG，头部由大量长十六进制 data-* 属性构成，尾部脚本在事件处理器内以 new Blob([html], {type:"text/html"}) 生成页面，并经 URL.createObjectURL 与 window.open(..., "_blank") 打开新标签，属客户端 HTML 走私/动态页面生成载体。ground_truth 的 URL 提取结果为空，说明载体本身不含静态钓鱼 URL，最终页面仅在交互后生成。由于内嵌 html 变量内容未被解出，无法验证其中是否含凭证表单或品牌仿冒元素，静态分析应止于加载器行为边界。

**本地磁盘实测证据锚点**：
- 文件实测 1,039,684 字节，magic 为 <svg dat，头部由大量长十六进制 data-* 属性构成，具备载荷混淆特征。
- 尾部脚本实测包含 var blob = new Blob([html], {type:"text/html"}); var url = URL.createObjectURL(blob); window.open(url, "_blank")，即客户端合成 HTML 页面并新标签打开。
- ground_truth 提取的 URL 列表为空，载体零静态钓鱼 URL，最终页面仅在运行时生成。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称钓鱼 HTML「加密封存于 <![CDATA[ 数组」，但 ground_truth 仅见 data-* 长十六进制属性与尾部 Blob 构造，未见 CDATA 封装，也未解出完整钓鱼 HTML。
- 原报告称 Blob 内为仿冒登录/凭证页面，ground_truth 未恢复 html 变量内容，无法验证其中含密码框或品牌元素。
- 标题的「点击事件触发」只能从尾部事件处理器代码推断，ground_truth 未展示 click 监听注册语句，属合理推断而非字节确证。
- 静态特征标记 inline_brand_logo_b64、1_04mb_cdata_encrypted_payload 未在 ground_truth 中体现。
<!-- CLAUDE_AUDIT_END -->
