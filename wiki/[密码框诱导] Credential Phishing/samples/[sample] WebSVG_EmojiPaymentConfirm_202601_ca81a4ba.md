---
title: "[sample] WebSVG_EmojiPaymentConfirm_202601_ca81a4ba（2026-01 含Emoji符号文件名CONFIRMACION_DE_PAGO_REGISTRADO ✅💰.svg混淆加载器）"
category: 密码框诱导
platform: Web/SVG
family: SVG-EmojiPaymentPhish
sha256: ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ca81a4ba7e0ef624\ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-01-13"
attack_surface:
  - web_svg_inline_script_redirector
coercion_mechanisms:
  - emoji_highlighted_payment_confirmation_lure
  - fake_loading_image_placeholder
evasion_techniques:
  - unicode_emoji_in_malicious_svg_filename
  - 61kb_obfuscated_inline_svg_js
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebSVG_EmojiPaymentConfirm_202601_ca81a4ba（2026-01 含Emoji符号文件名CONFIRMACION_DE_PAGO_REGISTRADO ✅💰.svg混淆加载器）

> **一句话画像**：**2026-01-13** 捕获的 61.2 KB 付款回单 SVG 实样，文件名刻意嵌入绿勾与钱袋 **Emoji 符号（`CONFIRMACION_DE_PAGO_REGISTRADO ✅💰_07_44.svg`）**提升收件箱视觉点击率，打开后仅示 `loading image...` 同时运行混淆 JS 跳转凭据钓鱼页或投放二阶段载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `SVG-EmojiPaymentPhish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `CONFIRMACION_DE_PAGO_REGISTRADO ✅💰_07_44.svg` / `2026-01-13` / `61,273` 字节 |
| 静态脚本与结构特征 | `js_obf, svg_container` |
| 本地解包实体路径 | [ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ca81a4ba7e0ef624/ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\ca81a4ba7e0ef624\ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **2026 Emoji 视觉吸睛命名 + 加载态伪装**：代表 2026 年西语区财务钓鱼附件在邮件列表视觉社工上的最新变体。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_inline_script_redirector`
  - 诱导/胁迫机制：`emoji_highlighted_payment_confirmation_lure, fake_loading_image_placeholder`
  - 规避与对抗特征：`unicode_emoji_in_malicious_svg_filename, 61kb_obfuscated_inline_svg_js`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
