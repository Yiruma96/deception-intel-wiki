---
title: "[sample] WebSVG_ReadonlyEmailPwdForm_bec87295（2025-03 227KB伪PDF订单SVG：只读邮箱框+真实password输入框+Gyazo外链品牌图标）"
category: 密码框诱导
platform: Web/SVG
family: SVG-ReadonlyPwdPhish
sha256: bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bec872956a19247b\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-03-04"
attack_surface:
  - web_svg_foreignobject_password_form
coercion_mechanisms:
  - sign_in_to_download_view_document_lure
  - readonly_locked_email_field_trust_cue
evasion_techniques:
  - svg_embedded_obfuscated_js_and_password_form
  - external_gyazo_brand_logo_hotlink
solvable_layers:
  - page-tagger
  - 3B-Agent
  - SG
  - HSDR
parent_event: "[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebSVG_ReadonlyEmailPwdForm_bec87295（2025-03 227KB伪PDF订单SVG：只读邮箱框+真实password输入框+Gyazo外链品牌图标）

> **一句话画像**：227.9 KB 伪造 PDF 订单清单 SVG 实样（`Order List Items selected___PDF.svg`）：通过 `readonly="readonly"` 锁定受害者邮箱输入框强化“专属加密文档”错觉，叠加真实 `<input id="password" type="password">` 与混淆 JS 表单外传，并从图床 `i[.]gyazo[.]com` 动态加载品牌图标以躲避静态图像哈希查杀。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `SVG-ReadonlyPwdPhish` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `Order List Items selected___PDF.svg` / `2025-03-04` / `227,982` 字节 |
| 静态脚本与结构特征 | `pwd_input, js_obf, form_xhr, svg_container` |
| 静态提取外链（已脱敏） | `hxxps://i.gyazo.com/60b10aff72d152ee6ffe48e49dcb2fad.png` |
| 本地解包实体路径 | [bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bec872956a19247b/bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bec872956a19247b\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bec872956a19247bcb657c4af919d2adc577160c06e58849a38d2fa15e837b63.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **SVG 载体只读邮箱 + 密码框实证**：与 Wave 20 `8f04100e`（Adobe Security HTML 只读预填）形成跨 HTML/SVG 载体对照，证明 `page-tagger` 必须对本地 `file://` 打开的 `.svg` 渲染态一视同仁检测密码框。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_foreignobject_password_form`
  - 诱导/胁迫机制：`sign_in_to_download_view_document_lure, readonly_locked_email_field_trust_cue`
  - 规避与对抗特征：`svg_embedded_obfuscated_js_and_password_form, external_gyazo_brand_logo_hotlink`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `SG` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
