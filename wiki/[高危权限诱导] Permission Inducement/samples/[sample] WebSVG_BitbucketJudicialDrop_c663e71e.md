---
title: "[sample] WebSVG_BitbucketJudicialDrop_c663e71e（2025-06 996KB司法传票SVG滥用合法Bitbucket Downloads直链分发恶意载荷与随机UUID防重）"
category: 高危权限诱导
platform: Web/SVG
family: LATAM-BitbucketSVG
sha256: c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c663e71ee3a551fa\c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c663e71ee3a551fa376a21a408e728fc66cfa6c1a0c9fd17e49f858e8482613f.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-06-12"
attack_surface:
  - web_svg_legit_code_host_dropper
coercion_mechanisms:
  - colombian_judicial_control_court_summons_scare
evasion_techniques:
  - legitimate_bitbucket_org_downloads_hosting
  - per_sample_uuid_timestamp_hash_busting
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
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
