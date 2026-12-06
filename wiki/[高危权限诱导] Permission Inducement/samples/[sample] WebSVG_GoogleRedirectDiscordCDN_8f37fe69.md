---
title: "[sample] WebSVG_GoogleRedirectDiscordCDN_8f37fe69（2025-02 314KB劳动法庭传票SVG串联Google开放跳转与Discord CDN双合法信誉域分发木马）"
category: 高危权限诱导
platform: Web/SVG
family: LATAM-GoogleDiscordSVG
sha256: 8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8f37fe69bb04a092\8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-02-21"
attack_surface:
  - web_svg_chained_trusted_domain_dropper
coercion_mechanisms:
  - bogota_labor_court_20_lawsuit_admission_scare
evasion_techniques:
  - google_com_url_redirect_to_discord_cdn_chain
  - random_html_comment_hash_busting
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebSVG_GoogleRedirectDiscordCDN_8f37fe69（2025-02 314KB劳动法庭传票SVG串联Google开放跳转与Discord CDN双合法信誉域分发木马）

> **一句话画像**：2025-02 捕获的 314 KB 波哥大第 20 劳动法庭 SVG 实样（同波次另见 `6700784e`、`51e00e66` 夹带随机注释 `Comentario aleatorio 8270` 变异哈希）：通过将 **`www[.]google[.]com/url?q=` 合法搜索跳板串联 `cdn[.]discordapp[.]com/attachments/...`**，全程仅出现 Google 与 Discord 两大顶级高信誉域名完成恶意远控投放。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Web/SVG` / `LATAM-GoogleDiscordSVG` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Juzgado 20 Laboral Circuito de Bogotá 2.SVG` / `2025-02-21` / `314,835` 字节 |
| 静态脚本与结构特征 | `saas_exfil, svg_container` |
| 静态提取外链（已脱敏） | `hxxps://www.google.com/url?q=hxxps://cdn.discordapp.com/attachments/1342228310716846292/1342230707740610613/1ADMISION_DEMANDA_LA` |
| 本地解包实体路径 | [8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f37fe69bb04a092/8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\8f37fe69bb04a092\8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.zip`) |
| 挂载主事件档案 | [[[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持]] |

## 2. 实际攻击手法与静态逆向实证

- **双顶级白域名串联跳板（Google -> Discord CDN）实证**：揭示为何纯 URL 信誉白名单会被击穿，必须对重定向终态可执行/脚本落盘执行端侧行为审查。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_chained_trusted_domain_dropper`
  - 诱导/胁迫机制：`bogota_labor_court_20_lawsuit_admission_scare`
  - 规避与对抗特征：`google_com_url_redirect_to_discord_cdn_chain, random_html_comment_hash_busting`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
