---
title: "[sample] WebSVG_MaerskBillOfLadingBlob_bc2db918（121KB仿马士基海运提单MAEU109755452_Bill_of_Lading SVG：假文件生成进度条+客户端Blob走私）"
category: 高危权限诱导
platform: Web/SVG
family: SVG-MaerskBlobSmuggle
sha256: bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bc2db918859eb528\bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-08-20"
attack_surface:
  - web_svg_blob_file_smuggling
coercion_mechanisms:
  - fake_maersk_bill_of_lading_auto_download_ui
evasion_techniques:
  - 121kb_svg_blob_smuggling_shipment_document_pdf
  - flaticon_and_maersk_brand_trust_camouflage
solvable_layers:
  - SG
  - HSDR
  - page-tagger
  - 3B-Agent
parent_event: "[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
---

# [sample] WebSVG_MaerskBillOfLadingBlob_bc2db918（121KB仿马士基海运提单MAEU109755452_Bill_of_Lading SVG：假文件生成进度条+客户端Blob走私）

> **一句话画像**：2025-08-20 捕获的 121.8 KB 仿全球航运巨头 **马士基（Maersk）** 提单 SVG 实样（`MAEU109755452_Bill_of_Lading_2025-08-18.svg`）：渲染 `Preparing Your Shipment Document... ✅ Shipment_Document.pdf` 自动生成界面，后台借客户端 `Blob` 走私离线释放恶意载荷并随后跳转真实 `maersk[.]com` 掩人耳目。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628` |
| 所属赛道 / 平台 / 家族 | `高危权限诱导` / `Web/SVG` / `SVG-MaerskBlobSmuggle` |
| 样本来源池 | `MalwareBazaar_Live`（本地长期持久化实样） |
| 原始文件名 / 首次捕获 / 体积 | `MAEU109755452_Bill_of_Lading_2025-08-18.svg` / `2025-08-20` / `121,850` 字节 |
| 静态脚本与结构特征 | `js_obf, blob_smuggle, svg_container` |
| 静态提取外链（已脱敏） | `hxxps://cdn-icons-png.flaticon.com/512/337/337946.png, hxxps://www.maersk.com/` |
| 本地解包实体路径 | [bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bc2db918859eb528/bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\bc2db918859eb528\bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.zip`) |
| 挂载主事件档案 | [[[事件] VenomRAT假货运SVG附件与ScrubCrypt隐蔽HVNC桌面劫持]] |

## 2. 实际攻击手法与静态逆向实证

- **外贸海运提单 SVG 离线走私 + 官站回跳掩护**：零外网载荷下载行为即可落盘木马，端侧需结合 `SG`（SVG 内 `Blob/createObjectURL`）与 `HSDR` 落地文件拦截。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_blob_file_smuggling`
  - 诱导/胁迫机制：`fake_maersk_bill_of_lading_auto_download_ui`
  - 规避与对抗特征：`121kb_svg_blob_smuggling_shipment_document_pdf, flaticon_and_maersk_brand_trust_camouflage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验超长空格/Emoji 欺骗命名 SVG、内联 `<input type="password">` 与巨型 Blob 走私、NFCGate 免责声明 + `HostApduService` 极简 8–10 权限结构、GoldFactory `CN=Th` 证书与跨语种简体中文残留、伪 `Google Inc.` / AOSP 泄露密钥及零无障碍 `PackageInstaller.Session` 特征。
  - **HSDR（高敏行为识别）**：实时监测 `mshta` ActiveX 调用、Google→Discord / Bitbucket 链式下载脚本落地、纯内存/动态 DEX 加载、NFC APDU 转发与 `FLAG_SECURE` 探测后的无障碍截屏绕过。
  - **page-tagger / 3B-Agent（语义研判）**：覆盖本地渲染 `.svg` 中的只读预填密码框与 SWIFT/马士基假下载卡片、假央行/政务贴卡引导及巴西银行安全包/垃圾通知清理借口，严守良性工具误报率 `< 1%`。
