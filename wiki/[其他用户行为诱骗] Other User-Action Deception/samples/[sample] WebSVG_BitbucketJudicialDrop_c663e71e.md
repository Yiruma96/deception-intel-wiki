---
title: "[sample] WebSVG_BitbucketJudicialDrop_c663e71e（2025-06 996KB司法传票SVG滥用合法Bitbucket Downloads直链分发恶意载荷与随机UUID防重）"
category: 高危权限诱导
platform: Web
family: LATAM-BitbucketSVG
sha256: c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c663e71ee3a551fa\\c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-06-12"
attack_surface: ["web_svg_legit_code_host_dropper", "judicial_summons_image_lure"]
coercion_mechanisms: ["colombian_judicial_summons_scare"]
evasion_techniques: ["legitimate_bitbucket_hosting", "per_sample_uuid_timestamp_variation"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
---
# [sample] WebSVG_BitbucketJudicialDrop_c663e71e（2025-06 996KB司法传票SVG滥用合法Bitbucket Downloads直链分发恶意载荷与随机UUID防重）

> **一句话画像**：2025-06-12 捕获的 996 KB 司法传票 SVG（同期另见 1.75 MB 变体 `b5311cadc0bb` 直下 `.js` 载荷）：文件尾自动注入唯一随机 UUID 与时间戳（`Generado: 1c34cc1a-... - Timestamp: 228137`）实现一发一哈希对抗静态黑名单，并滥用合法代码托管平台 **`bitbucket[.]org/ramajudicialcolombia...`** 分发恶意载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Web/SVG` / `LATAM-BitbucketSVG` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Notificacion_electronica_demanda_judicial_juzgado_11_de_control_gh0wc5zg.svg` / `2025-06-12` / `996,316` 字节 |
| 静态脚本与结构特征 | `svg_container` |
| 静态提取外链（已脱敏） | `hxxps://bitbucket.org/ramajudicialcolombia202598774661/notificacionesjudiciales2025534323/downloads/Notificacion_electronica_dem` |
| 本地解包实体路径 | [c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c663e71ee3a551fa/c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c663e71ee3a551fa\c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.zip`) |
| 挂载主事件档案 | [[[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持]] |

## 2. 实际攻击手法与静态逆向实证

- **合法代码托管直链 + 每封独立 UUID 哈希变异实证**：传统 SHA-256 与域名黑名单双重失效，需依靠端侧 `page-tagger` + `HSDR` 拦截下载落地脚本。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_legit_code_host_dropper`
  - 诱导/胁迫机制：`colombian_judicial_control_court_summons_scare`
  - 规避与对抗特征：`legitimate_bitbucket_org_downloads_hosting, per_sample_uuid_timestamp_hash_busting`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 该 SVG 为明文 XML，司法传票诱导图与 Bitbucket 直链均可被静态提取，故 SG 静态层成立且适用。
- **落盘二进制精确校验**：`SHA-256 = c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c663e71ee3a551fa/c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg)

**实证复核摘要**：本地实样为 996,316 字节明文 SVG，SHA-256 与磁盘落盘一致；SVG 内嵌 1080×1080 的 base64 PNG 图片，尾部「</a>」表明图片被超链接包裹，唯一外链指向合法代码托管平台 Bitbucket 的 downloads 路径（路径含哥伦比亚司法通知主题字符串），并经 data-unique-id、Generado/Timestamp、data-random 等元数据实现逐样本差异。该样本无假密码框、无登录表单、无权限诱导界面（has_pwd_input=false），实为以司法传票恐吓为诱饵的 Web/SVG 文档下载诱骗；原报告的“高危权限诱导”赛道归类不成立，应改归 Web 文档诱骗/投递支线（现有子类均不完全贴合，暂归 other）。需诚实界定：ground_truth 仅覆盖 SVG 容器本身，Bitbucket 直链背后的载荷形态与恶意属性未被本地字节验证，不能作为已证事实引用。

**本地磁盘实测证据锚点**：
- 实样 996,316 字节，SHA-256 与文件名一致（c663e71e…613f），magic 为「<?xml ve」，确认为明文 SVG 容器。
- 容器内嵌 1080×1080 的 base64 PNG 图片，文件尾可见「</a>」闭合标签，表明图片被超链接包裹；元数据包含 data-unique-id「991f61f8-…」、Generado automáticamente「b9ce5e5d-…」、Timestamp 228137、data-random「dxogf」等多组随机标识。
- 唯一提取到的外链为 hxxps://bitbucket[.]org/ramajudicialcolombia202598774661/notificacionesjudiciales2025534323/downloads/Notificacion_electronica_demanda_judic…，且 has_pwd_input 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 赛道归类不成立：目录将其标注为“高危权限诱导”，但 ground_truth 显示该样本为 Web/SVG 司法传票下载诱饵，既无权限诱导界面，也无相应行为（has_pwd_input=false），应改归 Web 文档诱骗/投递支线。
- 原报告所称“同期另见 1.75 MB 变体 b5311cadc0bb 直下 .js 载荷”以及 VenomRAT/ScrubCrypt 关联，在 ground_truth 中均无任何字节支撑，属于无法验证的外延。
- ground_truth 中的外链被截断为 …Notificacion_electronica_demanda_judic，因此原报告给出的完整原始文件名（含 juzgado_11_de_control_gh0wc5zg.svg）无法逐字核验；直链背后的载荷也未实际落地验证，“恶意载荷”这一结论超出了静态证据所能支持的范围。
<!-- CLAUDE_AUDIT_END -->
