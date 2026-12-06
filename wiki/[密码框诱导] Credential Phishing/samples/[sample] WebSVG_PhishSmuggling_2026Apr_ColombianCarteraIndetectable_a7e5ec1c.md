---
title: "[sample] WebSVG_PhishSmuggling_2026Apr_ColombianCarteraIndetectable_a7e5ec1c（2026-04-20 西语司法催收SVG实样PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg：海量透明图元噪音伪装+CDATA加密Blob走私）"
category: 密码框诱导
platform: Web/SVG
family: LATAM-SVG-Smuggling
sha256: a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767
archive_sha256: 3c456e0dce6fc4b2e26efdea19ddb6390037fc4faf299e7122bb964d4928f7de
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7e5ec1cea5bfcdd\a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface:
  - web_svg_embedded_script_smuggling
  - web_blob_phish_launcher
coercion_mechanisms:
  - spanish_judicial_debt_collection_pdf_lure
evasion_techniques:
  - transparent_opacity_0_svg_shape_noise_padding
  - cdata_encrypted_string_array
  - anti_analysis_cloak
solvable_layers:
  - SG
  - page-tagger
  - 3B-Agent
parent_event: "[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
---

# [sample] WebSVG_PhishSmuggling_2026Apr_ColombianCarteraIndetectable_a7e5ec1c（2026-04-20 西语司法催收SVG实样PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg：海量透明图元噪音伪装+CDATA加密Blob走私）

> **一句话画像**：**2026-04-20** 捕获的拉美西语司法催收 SVG 钓鱼实样（文件名赤裸暴露黑产测试标签 `PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg`，“债务催收凭证_免杀版”，637.2 KB）：在尾部海量注入 **`fill='transparent' opacity='0'`** 的无意义 `<circle>`、`<rect>` 与随机十六进制 `<text>` 透明图元稀释恶意代码占比并混淆结构哈希，主体借 `<![CDATA[` 加密数组在浏览器侧动态拼装 `new Blob` 投放钓鱼/恶意载荷。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/SVG` / `LATAM-SVG-Smuggling` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg` / `2026-04-20` / `637,223` 字节 |
| 文件形态 / 静态特征标记 | `svg` / `js_obfuscation, html_smuggling_blob, anti_analysis_cloak, svg_container, inline_brand_logo_b64` |
| 本地解包实体路径 | [a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7e5ec1cea5bfcdd/a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7e5ec1cea5bfcdd\a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg`) |
| 本地加密归档包（密码 `infected`） | [a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.zip`) |
| 挂载主事件档案 | [[[事件] 企业语音留言与DocuSign电子签SVG走私钓鱼及假MDM静默纳管]] |

## 2. 实际攻击手法与静态逆向实证

- **透明零不透明度 SVG 节点抗哈希/抗 ML 特征稀释**：直接从源码尾部提取 `<circle cx='481' cy='177' r='18' fill='transparent' opacity='0' />`、`<rect ... opacity='0' />` 与 `<text ... opacity='0'>d1f3b3</text>` 噪声填充，用户视觉完全不可见却使传统文件哈希、熵值与 DOM 节点比例特征大幅偏移。
- **文件名自曝“免杀”工程背景**：`_indetectable.svg` 印证攻击者专门针对邮件安全网关与端侧扫描器迭代 SVG 走私模板。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_svg_embedded_script_smuggling, web_blob_phish_launcher`
  - 诱导/胁迫机制：`spanish_judicial_debt_collection_pdf_lure`
  - 规避与对抗特征：`transparent_opacity_0_svg_shape_noise_padding, cdata_encrypted_string_array, anti_analysis_cloak`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：在 SVG 静态解析阶段剥离 `opacity='0'` / `fill='transparent'` 噪声节点后再提取 `<script>`/`<![CDATA[`，并对 `SVG + CDATA 大数组 + Blob/createObjectURL` 强组合一票否决。
  - **page-tagger / 3B-Agent**：拦截由本地 `.svg` 文件动态派生出的 `blob:` 钓鱼登录页或下载窗。
