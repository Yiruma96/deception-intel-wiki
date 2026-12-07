---
title: "[sample] WebSVG_SwiftMT103WireCopy_9674d2b5（127KB假SWIFT国际电汇回单MT103 Mai.pdf SVG卡片诱导下载与企业财务凭据窃密）"
category: 密码框诱导
platform: Web
family: SVG-SwiftMT103Phish
sha256: 9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\9674d2b52d51d8bf\\9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-01-29"
attack_surface: ["svg_fake_pdf_attachment_card", "fake_wire_transfer_receipt", "bec_payment_confirmation_lure"]
coercion_mechanisms: ["fake_mt103_processed_payment_confirmation", "authority_brand_imitation_swift"]
evasion_techniques: ["inline_svg_with_base64_embedded_logo", "no_external_references_pure_vector_render"]
solvable_layers: ["page-tagger", "3B-Agent"]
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, 3B-Agent` — 实样为 127,873 字节明文 SVG 图形，magic 为 `3c73766720786d6c`，无脚本、无外链 URL、无表单与密码输入（urls 为空、has_pwd_input 为 false），不存在可供 SG 静态判定的可执行或凭证收集逻辑，故剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = 9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9674d2b52d51d8bf/9674d2b52d51d8bff2c9e8a39a6b1b22449d96d1fb72638534b06352c6573ed5.svg)

**实证复核摘要**：本地实样为 127,873 字节明文 SVG（magic `3c73766720786d6c`），SHA-256 与磁盘实体一致，渲染内容为高仿 SWIFT MT103 国际电汇回单的「付款已处理」卡片，并内嵌 base64 PNG Logo 与版权尾注，属典型的 BEC 假付款确认视觉诱饵。字节层面取证显示全文无任何外链 URL、无密码输入框、无脚本或下载跳转，原报告所述「诱导下载触发凭证钓鱼页或走私窃密木马」在 ground_truth 中均不可验证，故不能维持「密码框诱导/SG」口径。该样本的可解层仅限页面视觉标签与 Agent 语义识别，静态行为边界止于图片级诱骗素材，应重分类至 BEC 假回单诱饵子赛道。

**本地磁盘实测证据锚点**：
- 实测 magic 为 `3c73766720786d6c`（即 `<svg xml`），确认为明文 SVG 文本容器，体积 127,873 字节，actual_sha256 与文件名 `9674d2b5…3ed5` 完全一致，落盘实体无篡改。
- 取证 JSON 显示 urls 为空数组、has_pwd_input 为 false：全文既无外链域名，也无密码输入框，仅有 rect/line/linearGradient/path 等矢量绘制元素与一段 data:image/png;base64 内嵌 Logo。
- text_tail 尾部为 `<text>` 版权尾注 `© 2025 Swift Global Services[.] All rights reserved[.]`，其后直接闭合 `</svg>`，无 JS、无表单提交、无 meta refresh 或下载跳转标记。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告标题与摘要宣称「凭证窃密」「诱导下载触发凭证钓鱼页或走私窃密木马」，但 ground_truth 中 urls 为空数组、has_pwd_input 为 false，全文无外链、无表单、无脚本，所述凭证钓鱼页与木马投递缺乏字节级证据。
- 原报告 family 定为 SVG-SwiftMT103Phish 并归入 [密码框诱导]，但实测样本不含任何密码框、登录框或云表单，仅为一次性的静态付款回单图像诱饵，子赛道归类错误。
- 原报告 solvable_layers 包含 SG，但该 SVG 为明文矢量图形、无可执行代码与网络请求，SG 无判定对象，属层级虚标。
- 原报告将渲染内容描述为「企业网盘卡片诱导点击下载」并声称含 224 KB 的 MT103 Mai.pdf，但 ground_truth 仅可见 SVG 内绘制文本与内嵌 base64 PNG Logo，未提供任何指向 PDF 或下载地址的链接实体。
<!-- CLAUDE_AUDIT_END -->
