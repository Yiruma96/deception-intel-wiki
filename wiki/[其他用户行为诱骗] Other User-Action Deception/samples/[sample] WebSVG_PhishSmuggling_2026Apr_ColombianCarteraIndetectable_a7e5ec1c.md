---
title: "[sample] WebSVG_PhishSmuggling_2026Apr_ColombianCarteraIndetectable_a7e5ec1c（2026-04-20 西语司法催收SVG实样PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg：海量透明图元噪音伪装+CDATA加密Blob走私）"
category: 密码框诱导
platform: Web
family: LATAM-SVG-Smuggling
sha256: a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767
archive_sha256: 3c456e0dce6fc4b2e26efdea19ddb6390037fc4faf299e7122bb964d4928f7de
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a7e5ec1cea5bfcdd\\a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["svg_embedded_script", "encoded_cdata_blob"]
coercion_mechanisms: ["no_observable_coercion_surface"]
evasion_techniques: ["transparent_svg_shape_padding", "encoded_string_array_in_cdata", "no_visible_text_lure"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — SVG 明文层仅有 XML 骨架与 opacity='0' 的透明图元噪音，全文无任何可见诱饵文案、登录表单或密码输入框，真正的投放逻辑封装在编码字符串数组内、静态无法还原语义，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7e5ec1cea5bfcdd/a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767.svg)

**实证复核摘要**：该样本是一个 637 KB 的明文 SVG 容器，主体为 `<script><![CDATA[` 包裹的多段编码字符串数组，另以海量 `fill='transparent' opacity='0'` 图元与零透明度十六进制文本稀释代码占比、干扰结构哈希，属典型的 SVG 走私投递器。实测字节中不存在任何假密码弹窗、网页登录框或银行覆盖层，`urls` 为空、`has_pwd_input` 为 false，因此不能按『密码框诱导』维持原口径，应降格为无可见交互界面的静默投递子轨。真正的投放目标被封装在编码数组中，静态分析无法还原其外联域名与最终载荷内容，本报告仅对容器结构、噪音填充与编码封装边界负责。原 MD 中的原始文件名、捕获时间、来源池与『内联品牌 logo base64』均无 ground_truth 支撑，须删除或另行取证。

**本地磁盘实测证据锚点**：
- text_head 显示文件为明文 SVG 容器：`<?xml version="1[.]0" encoding="UTF-8"?><svg xmlns="hxxp://www[.]w3[.]org/2000/svg" …>`，紧随其后即为 `<script><![CDATA[` 内嵌字符串数组（如 `IBcpMyIsDTMOHSsvMAobTGd/Vl5XT1cWb0dsfV05MisZXz49cUsPSCAnBhNaCBAWez0pMy`），内容为编码/加密形态、静态不可读。
- text_tail 显示文件尾部为大量 `fill='transparent' opacity='0'` 的 `<circle>/`<rect>/`<ellipse>` 与 `opacity='0'` 的随机十六进制 `<text>`（如 `d1f3b3`、`7ecc7e`、`f61330`），构成纯透明噪音填充，无可见渲染内容。
- ground_truth 中 `urls` 为空数组、`has_pwd_input` 为 false，`actual_sha256` 与文件名哈希 a7e5ec1cea5bfcdd2ebc4fb54e1c3a54335cef6a0e4e740c079dfb8200d6b767 一致，大小为 637,223 字节；未检出任何密码输入、外链或可见诱饵界面。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 记录的原交付文件名『PDF COMPROBANTE DE ACCION DE CARTERA_indetectable.svg』、捕获时间 2026-04-20、来源池 MalwareBazaar_Live_2026 在 ground_truth 中均无对应字段，磁盘文件名仅为哈希 a7e5ec1c….svg。
- 原 MD 的静态特征『inline_brand_logo_b64』及西语司法催收品牌/文案在 ground_truth 的 text_head/text_tail 中完全不可见，属无法验证的断言。
- 原 MD 将其归为『密码框诱导』并保留 SG 层，但实测 urls 为空、has_pwd_input 为 false，不存在任何密码框、登录框或伪造凭证界面，定性口径与实际字节不符。
<!-- CLAUDE_AUDIT_END -->
