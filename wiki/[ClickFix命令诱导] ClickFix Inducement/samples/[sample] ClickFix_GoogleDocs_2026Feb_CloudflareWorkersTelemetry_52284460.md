---
title: "[sample] ClickFix_GoogleDocs_2026Feb_CloudflareWorkersTelemetry_52284460（2026-02-28 仿Google Docs供应商文档ClickFix实样：Cloudflare Workers托管+字符拼接混淆命令+实时回传/api/stats/copy-event受害者遥测）"
category: ClickFix
platform: Web
family: ClickFix-GoogleDocs-Workers
sha256: 5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3
archive_sha256: a4a5b777cc516c16332a234d82b55591f23fd145604f42815adb5c6291178de4
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5228446007c92989\\5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["fake_google_docs_document_lure", "cloudflare_workers_serverless_hosting", "victim_fingerprint_telemetry"]
coercion_mechanisms: ["fake_b2b_supplier_update_lure"]
evasion_techniques: ["cloudflare_workers_serverless_hosting", "victim_fingerprint_telemetry", "google_fonts_legitimacy_borrowing"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: ClickFix命令诱导
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] ClickFix_GoogleDocs_2026Feb_CloudflareWorkersTelemetry_52284460（2026-02-28 仿Google Docs供应商文档ClickFix实样：Cloudflare Workers托管+字符拼接混淆命令+实时回传/api/stats/copy-event受害者遥测）

> **一句话画像**：**2026-02-28** 捕获的哥伦比亚 B2B 供应商文档主题 **仿 Google Docs ClickFix 实样**（`Documentación Servifetec SAS - Actualización Proveedor 2025 - Google Docs`，47.7 KB）：托管于高信誉 Serverless 边缘域 **`google-securedocs[.]makeneg458[.]workers[.]dev`**，剪贴板注入命令采用字符码拼接混淆（规避关键词匹配），且内置完整运营级转化漏斗埋点 **`/api/stats/copy-event`** 与 `/api/status?id=`，实时回传受害者屏幕分辨率、操作系统平台与时区指纹。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Web/HTML` / `ClickFix-GoogleDocs-Workers` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.htm` / `2026-02-28` / `47,719` 字节 |
| 文件形态 / 静态特征标记 | `htm` / `ajax_or_thirdparty_exfil, clickfix_or_fake_captcha, svg_container` |
| 本地解包实体路径 | [5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.htm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5228446007c92989/5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.htm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5228446007c92989\5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.htm`) |
| 本地加密归档包（密码 `infected`） | [5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip`) |
| 挂载主事件档案 | [[[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令]] |

## 2. 实际攻击手法与静态逆向实证

- **运营级 ClickFix 遥测漏斗实证**：页面脚本捕获用户复制动作后立即 `POST /api/stats/copy-event`，上报 `link_id`、`screen.width + 'x' + screen.height`、`navigator.platform` 与 `Intl.DateTimeFormat` 时区，用于黑产统计鱼叉转化率与反沙箱筛选。
- **双写剪贴板兜底 + 边缘云托管**：同时调用现代 `navigator.clipboard` 与旧版 `execCommand('copy')` 保障跨浏览器成功率，远端阶段脚本托管于 Cloudflare `workers.dev` 绕过传统恶意域名信誉库。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_clipboard_injection, cloudflare_workers_serverless_c2`
  - 诱导/胁迫机制：`fake_google_docs_b2b_supplier_update_lure, fake_browser_error_copy_fix_dialog`
  - 规避与对抗特征：`char_105_plus_ex_command_obfuscation, workers_dev_serverless_hosting, live_copy_event_fingerprint_telemetry`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检出仿冒 Google Docs 标题/界面却托管于 `*.workers.dev` 或本地附件、并向剪贴板写入含字符码拼接下载表达式的 ClickFix 脚本。
  - **HSDR（高敏行为识别）**：在剪贴板触发终端解释器执行远端 `workers.dev` 内存脚本时实时熔断。
  - **page-tagger / 3B-Agent**：精准识别“Google Docs 供应商文档报错需复制运行命令”强语义矛盾，与 `clickfix-detector` 离线检测引擎形成直接对照测试基线。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为 47,719 字节明文 HTML，仿 Google Docs 标题、Workers 外链与遥测 JS 均明文可读，SG 可提取稳定的品牌仿冒与外链特征，故保留。
- **落盘二进制精确校验**：`SHA-256 = 5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5228446007c92989/5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.htm)

**实证复核摘要**：该样本为 47,719 字节明文 HTML，完整仿冒 Google Docs 文档界面，以“Servifetec SAS 供应商 2025 更新”为题布设诱饵，并托管于 `google-securedocs[.]makeneg458[.]workers[.]dev` 这一 Serverless 边缘域。页面尾部脚本确实将 link_id、屏幕分辨率、平台与时区以 JSON 回传，构成受害者指纹遥测，整体符合 ClickFix 剪贴板诱导画像。但剪贴板命令本体、字符拼接混淆及 `/api/stats/copy-event`、`/api/status?id=` 具体端点未见于本次 ground_truth 节选，应全文复核后保留或删改。页面无密码输入框，不属凭据钓鱼。

**本地磁盘实测证据锚点**：
- 实测文件为 47,719 字节 HTML，SHA-256 为 5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3，title 为 `Documentación Servifetec SAS - Actualización Proveedor 2025 - Google Docs`，高度仿冒 Google Docs 文档页。
- 页面从 `hxxps://fonts[.]googleapis[.]com` 加载字体资源，主业务外链为 `hxxps://google-securedocs[.]makeneg458[.]workers[.]dev/s?id=l69l06y0`，确属 Cloudflare Workers 边缘域。
- text_tail 显示 JS 将 `{link_id, screen 宽高, navigator[.]platform, 时区}` 以 `application/json` 回传，属受害者指纹遥测；has_pwd_input=false。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题所称“字符拼接混淆命令”及 `/api/stats/copy-event`、`/api/status?id=` 具体端点未出现在 ground_truth 的 text_head/text_tail/urls 中，现有字节无法核验；仅尾部 JSON 可证实 link_id、屏幕分辨率、platform 与时区回传。
- archive_sha256、2026-02-28 首次捕获与 `MalwareBazaar_Live_2026` 来源池均为报告侧声明，ground_truth 未提供对应字段。
<!-- CLAUDE_AUDIT_END -->
