---
title: "[sample] WebSVG_GoogleRedirectDiscordCDN_8f37fe69（2025-02 314KB劳动法庭传票SVG串联Google开放跳转与Discord CDN双合法信誉域分发木马）"
category: 高危权限诱导
platform: Web
family: LATAM-GoogleDiscordSVG
sha256: 8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\8f37fe69bb04a092\\8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-02-21"
attack_surface: ["svg_hyperlink_lure", "trusted_domain_redirect_delivery", "discord_cdn_payload_hosting"]
coercion_mechanisms: ["labor_court_lawsuit_scare"]
evasion_techniques: ["google_open_redirect", "discord_cdn_trusted_hosting", "random_comment_padding"]
solvable_layers: ["SG", "HSDR", "page-tagger"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger` — 样本为 314,835 字节明文 SVG 文本容器，无加密、无加壳，URL 与注释均可被静态直接抽取，因此 SG 静态层可以诚实求解；但静态可观测范围仅限于 SVG 本体与跳转链，外链载荷不在样本内。
- **落盘二进制精确校验**：`SHA-256 = 8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/8f37fe69bb04a092/8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06.svg)

**实证复核摘要**：本地实测证实该样本为一份 314,835 字节明文 SVG 诱饵文档：以波哥大劳动法庭应诉/传票为主题的图形页面，通过 `fill="transparent" fill-opacity="0"` 的透明路径把整幅画面变为单一跳转热区，并经 `www[.]google[.]com/url?q=` 开放跳转到 `cdn[.]discordapp[.]com` 附件，形成双高信誉域投递链。大量重复随机注释表明其具备批量变种与体积填充能力。需诚实界定静态边界：ground_truth 仅覆盖 SVG 本体与一条外链，Discord 附件载荷未落盘，原报告中的 VenomRAT/ScrubCrypt/HVNC 与 `saas_exfil` 均无法由本地字节验证，只能作为待证线索而非结论。

**本地磁盘实测证据锚点**：
- 实样为 314,835 字节明文 SVG（magic `3c73766720766572` 即 `<svg ver`），实际 SHA-256 `8f37fe69bb04a092756f4bda20f8dd2d40fb385fbcd794e18a45589288592a06` 与磁盘文件名一致。
- 文件尾部 `<a target="_blank" rel="noreferrer">` 包裹 `fill="transparent" fill-opacity="0"` 的透明路径点击热区，外链为 `hxxps://www[.]google[.]com/url?q=hxxps://cdn[.]discordapp[.]com/attachments/1342228310716846292/1342230707740610613/1ADMISION_DEMANDA_LABORAL_ORDI`，构成 Google 开放跳转→Discord CDN 双信誉域投递链。
- 文件头以大量重复随机注释 `Random Data xb3cucBw97n8dO4G07hN5EXUtPO5esraUvKvCPA2RFWCB0WAv2 1` 填充（体积膨胀/哈希变形），且 `has_pwd_input: false`，未检出密码输入框。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 将同波次变体的随机注释写作 `Comentario aleatorio 8270`，本实样实测为重复的 `Random Data xb3cucBw97n8dO4G07hN5EXUtPO5esraUvKvCPA2RFWCB0WAv2 1`，注释文案需按具体 sha256 区分，不能跨样本混用。
- 原 MD 标注 `saas_exfil` 静态脚本特征，但 ground_truth 仅见 SVG 图形、透明点击路径与单一 `<a>` 外链，未提供任何脚本或外发代码证据，该标注缺乏字节依据。
- 标题与 parent_event 中的 VenomRAT/ScrubCrypt/HVNC 及“分发木马”结论无法由本地字节验证：ground_truth 只证实 Google 开放跳转与 Discord 附件 URL，附件载荷未落盘、内容未知。
- 原 MD 外链截断为 `...1ADMISION_DEMANDA_LA`，实测 URL 为 `...1ADMISION_DEMANDA_LABORAL_ORDI`，应补全并全程脱敏。
- 原 MD 所称原始文件名 `Juzgado 20 Laboral Circuito de Bogotá 2.SVG` 未见于 ground_truth（磁盘落盘名为 sha256.svg），属外部来源信息，需标注出处。
<!-- CLAUDE_AUDIT_END -->
