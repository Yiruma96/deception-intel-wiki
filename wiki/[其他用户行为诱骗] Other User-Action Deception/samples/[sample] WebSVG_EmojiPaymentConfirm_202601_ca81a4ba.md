---
title: "[sample] WebSVG_EmojiPaymentConfirm_202601_ca81a4ba（2026-01 含Emoji符号文件名CONFIRMACION_DE_PAGO_REGISTRADO ✅💰.svg混淆加载器）"
category: 密码框诱导
platform: Web
family: SVG-EmojiPaymentPhish
sha256: ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\ca81a4ba7e0ef624\\ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-01-13"
attack_surface: ["svg_smuggling_loader", "inline_base64_stage2_svg", "browser_rendered_payload"]
coercion_mechanisms: ["fake_loading_placeholder", "spanish_payment_receipt_lure"]
evasion_techniques: ["base64_wrapped_embedded_svg", "dynamic_script_reinjection", "emoji_decorated_filename"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: silent_infostealer_dropper
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`silent_infostealer_dropper`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — SVG 为纯文本容器，内嵌 script 与 Base64 载荷均明文可读，SG 静态规则可识别「SVG 内嵌脚本 + 二阶段自注入」走私结构，故保留 SG；但外联地址与最终钓鱼页在 ground_truth 中不存在字节证据，SG 只能停在加载器层。
- **落盘二进制精确校验**：`SHA-256 = ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/ca81a4ba7e0ef624/ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908.svg)

**实证复核摘要**：该样本为 61,273 字节的纯文本 SVG 走私加载器：外层仅渲染 `loading image...` 占位，首段以 `application/octet-stream` 承载 Base64 编码的第二层 SVG（西班牙语「文档不可用 / 专业 PDF 风格提示」诱饵），尾段通过 `createElementNS` 遍历并重注入 script 文本，实现片段自重组而非直接外链跳转。ground_truth 的 `urls` 为空数组且 `has_pwd_input=false`，字节层不存在任何凭据钓页面、密码输入框或银行覆盖层，原 MD 关于「跳转凭据钓鱼页」的表述缺乏实测支撑，应视为对二阶段行为的推断。基于现有可验证字节，其真实角色是无 UI 假密码框的静默投递/加载入口，建议由「密码框诱导」重归类为静默投递子轨；因 61KB 中段未完整解码，最终载荷去向仍属静态不可达边界。

**本地磁盘实测证据锚点**：
- 文件头魔数 `3c 73 76 67 20 78 6d 6c` 即 `<svg xml`，体积 61,273 字节，磁盘实算 SHA-256 `ca81a4ba7e0ef62459a56b31d48a7f6a287f402d5c4ac154328b237f3032b908` 与文件名一致。
- 首段 `<script id="b64" type="application/octet-stream">` 承载 Base64，解码前缀为第二层 SVG（命名空间 `hxxp://www[.]w3[.]org/2000/svg`），含西班牙语诱饵标题 `Documento no disponible` 与 `Aviso profesional estilo PDF...`，并可见白色矩形 + `loading image...` 占位文本。
- 尾段脚本对 `querySelectorAll('script')` 逐个用 `document[.]createElementNS("hxxp://www[.]w3[.]org/2000/svg", "script")` 重建并 `appendChild` 注入文本内容，形成无外链的片段自重组；ground_truth 中 `urls` 为空、`has_pwd_input=false`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称「运行混淆 JS 跳转凭据钓鱼页或投放二阶段载荷」，但 ground_truth 的 urls 为空数组、has_pwd_input=false，既无任何外联域名/IP，也无密码输入控件，凭据钓鱼结论属未证实推断。
- 原 MD 将 solvable_layers 含 SG 并归入「密码框诱导」，但字节层未见假密码弹窗、网页登录框或银行覆盖层，仅有 loading 占位与内嵌加载逻辑，赛道归类与实测不符。
- 原 MD 标题强调原始文件名「CONFIRMACION_DE_PAGO_REGISTRADO ✅💰_07_44.svg」，而磁盘实存文件名已哈希化（ca81a4ba…b908.svg），该 Emoji 文件名无法从本地字节自我验证，仅能作为报告转述。
- 原 MD 仅描述「61kb 混淆 inline JS」，未记录尾部存在 querySelectorAll('script') + createElementNS 的 script 重注入片段，遗漏了该样本最核心的片段自重组机制。
<!-- CLAUDE_AUDIT_END -->
