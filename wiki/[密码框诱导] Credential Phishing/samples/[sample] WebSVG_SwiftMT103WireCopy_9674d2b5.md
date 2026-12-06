---
title: "[sample] WebSVG_SwiftMT103WireCopy_9674d2b5（127KB假SWIFT国际电汇回单MT103 Mai.pdf SVG卡片诱导下载与企业财务凭据窃密）"
category: 密码框诱导
platform: Web/SVG
family: SVG-SwiftMT103Phish
sha256: 9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9674d2b52d51d8bf\9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-01-29"
attack_surface:
  - web_svg_fake_pdf_download_card
coercion_mechanisms:
  - swift_mt103_processed_wire_transfer_copy_lure
evasion_techniques:
  - 127kb_svg_imitating_pdf_preview_attachment_card
solvable_layers:
  - page-tagger
  - 3B-Agent
  - SG
parent_event: "[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebSVG_SwiftMT103WireCopy_9674d2b5（127KB假SWIFT国际电汇回单MT103 Mai.pdf SVG卡片诱导下载与企业财务凭据窃密）

> **一句话画像**：127.8 KB 仿国际电汇水单 SVG 实样 `Mai Swift-TT220412 Report.svg`：渲染高仿企业网盘“付款回单已处理”卡片（显示 `Payment Transmission copy · Processed · MT103 Mai.pdf · 224 KB`），诱导外贸财务人员点击下载触发凭证钓鱼页或走私窃密木马。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `SVG-SwiftMT103Phish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Mai Swift-TT220412 Report.svg` / `2025-01-29` / `127,873` 字节 |
| 静态脚本与结构特征 | `svg_container` |
| 本地解包实体路径 | [9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9674d2b52d51d8bf/9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9674d2b52d51d8bf\9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **外贸 SWIFT MT103 视觉卡片 SVG 实证**：以矢量图模拟 PDF 附件预览卡片规避邮件附件查杀，精准命中企业财务收款核对心理。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_fake_pdf_download_card`
  - 诱导/胁迫机制：`swift_mt103_processed_wire_transfer_copy_lure`
  - 规避与对抗特征：`127kb_svg_imitating_pdf_preview_attachment_card`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `SG`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
