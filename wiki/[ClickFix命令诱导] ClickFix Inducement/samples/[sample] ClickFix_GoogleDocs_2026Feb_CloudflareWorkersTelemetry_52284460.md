---
title: "[sample] ClickFix_GoogleDocs_2026Feb_CloudflareWorkersTelemetry_52284460（2026-02-28 仿Google Docs供应商文档ClickFix实样：Cloudflare Workers托管+字符拼接混淆命令+实时回传/api/stats/copy-event受害者遥测）"
category: ClickFix
platform: Web/HTML
family: ClickFix-GoogleDocs-Workers
sha256: 5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3
archive_sha256: a4a5b777cc516c16332a234d82b55591f23fd145604f42815adb5c6291178de4
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5228446007c92989\5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.htm"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5228446007c92989151fbb027e6d887c4c985e4524d6e8c065488095c896e6d3.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - clickfix_clipboard_injection
  - cloudflare_workers_serverless_c2
coercion_mechanisms:
  - fake_google_docs_b2b_supplier_update_lure
  - fake_browser_error_copy_fix_dialog
evasion_techniques:
  - char_105_plus_ex_command_obfuscation
  - workers_dev_serverless_hosting
  - live_copy_event_fingerprint_telemetry
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] Recorded Future披露ClickFix五簇行动仿冒QuickBooks财会与房产法务跨端诱导运行命令.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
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
