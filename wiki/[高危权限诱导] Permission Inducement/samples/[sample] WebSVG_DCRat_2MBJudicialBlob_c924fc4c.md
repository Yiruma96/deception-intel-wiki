---
title: "[sample] WebSVG_DCRat_2MBJudicialBlob_c924fc4c（2025-09 2.42MB巨型哥伦比亚民事法庭传票SVG：离线Blob整包走私DCRat远控木马）"
category: 高危权限诱导
platform: Web/SVG
family: DCRat-SVGSmuggle
sha256: c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c924fc4c8bb82c61\c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-09-11"
attack_surface:
  - web_svg_2mb_offline_blob_rat_smuggling
coercion_mechanisms:
  - colombian_civil_court_17_lawsuit_summons_scare
evasion_techniques:
  - 2_42mb_zero_visible_text_svg_rat_blob
  - obfuscated_inline_svg_js_delivery
solvable_layers:
  - SG
  - HSDR
parent_event: "[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebSVG_DCRat_2MBJudicialBlob_c924fc4c（2025-09 2.42MB巨型哥伦比亚民事法庭传票SVG：离线Blob整包走私DCRat远控木马）

> **一句话画像**：2025-09-11 捕获的 **2.42 MB** 巨型 `DCRat` 远控走私 SVG（`Notificacion Electronica Demanda En su contra Juzgado Civil 17.svg`）：以拉美高频“第 17 民事法庭电子起诉传票”制造法律恐慌，整包将 `DCRat` 载荷编码塞入 2.42 MB SVG 内部经客户端 `Blob` 离线还原投放。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Web/SVG` / `DCRat-SVGSmuggle` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Notificacion Electronica Demanda En su contra Juzgado Civil 17.svg` / `2025-09-11` / `2,423,622` 字节 |
| 静态脚本与结构特征 | `js_obf, blob_smuggle, svg_container` |
| 本地解包实体路径 | [c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c924fc4c8bb82c61/c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c924fc4c8bb82c61\c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip`) |
| 挂载主事件档案 | [[[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持]] |

## 2. 实际攻击手法与静态逆向实证

- **2.42 MB 零可见文本巨型 SVG 走私实证**：文件体积与纯矢量图常规特征严重背离，`SG` 对大体积含 `Blob/atob` 的 `.svg` 可直接高危阻断。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_2mb_offline_blob_rat_smuggling`
  - 诱导/胁迫机制：`colombian_civil_court_17_lawsuit_summons_scare`
  - 规避与对抗特征：`2_42mb_zero_visible_text_svg_rat_blob, obfuscated_inline_svg_js_delivery`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
