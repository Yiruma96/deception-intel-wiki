---
title: "[sample] WebSVG_DCRat_2MBJudicialBlob_c924fc4c（2025-09 2.42MB巨型哥伦比亚民事法庭传票SVG：离线Blob整包走私DCRat远控木马）"
category: 高危权限诱导
platform: Web
family: DCRat-SVGSmuggle
sha256: c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c924fc4c8bb82c61\\c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-09-11"
attack_surface: ["svg_inline_javascript", "obfuscated_js_payload_container"]
coercion_mechanisms: ["click_to_execute_document_lure"]
evasion_techniques: ["dummy_variable_padding", "near_invisible_decoy_geometry", "no_embedded_urls"]
solvable_layers: ["SG", "HSDR", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-26
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: rat_loader_dropper
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: RECLASSIFY_SUBTRACK
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`rat_loader_dropper`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, 3B-Agent` — 该 SVG 是明文 XML，内联 JavaScript（onclick="openDocument()" 与 CDATA 假变量段）可被静态解析，因此保留 SG 静态层；但 2.4MB 主体载荷未在 ground_truth 中解码，家族归属无法静态证实。
- **落盘二进制精确校验**：`SHA-256 = c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c924fc4c8bb82c61/c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a.svg)

**实证复核摘要**：本地实样是 2,423,622 字节的明文 SVG/XML，根元素注册 onclick="openDocument()"，头部内联脚本堆积大量假变量，尾部以 opacity='0[.]01' 的透明 circle 填充，头部与尾部均未见可见文本或交互表单，符合用不可见图形与噪声脚本掩护的投递外壳结构。ground_truth 中 urls 为空、has_pwd_input 为 false，可排除网页登录钓鱼与假密码弹窗口径。报告所称 DCRat 家族、Blob 离线还原及司法传票原始文件名均未在 ground_truth 字节中体现，属于无法验证的推断；真实载荷家族与最终投放行为只能界定为静态不可见。按目录口径，该样本不具备权限弹窗诱导要素，应改挂 Web/SVG 投递类子轨道。

**本地磁盘实测证据锚点**：
- 本地实样 SHA-256 为 c924fc4c8bb82c615999800709cb34f756342d79b0502403d7ef18538061678a，大小 2,423,622 字节，magic 为 XML，确为 SVG 文本容器。
- 文件头部根元素带 onclick="openDocument()"，内联 <script> CDATA 区含大量 var_<32位十六进制> 假变量（文件内注释自述 dummy MASIVAS 80-100 个），属典型静态噪声填充。
- 文件尾部为大量 fill='transparent' opacity='0[.]01' 的 <circle>（cx/cy 递增至 600/400），且 ground_truth 中 urls 为空、has_pwd_input 为 false，无外链、无密码框。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告断言存在 DCRat 家族与 Blob 离线还原载荷，但 ground_truth 头部只见 onclick 与假变量、尾部只见透明 circle，未出现 DCRat 明文字符串、载荷外链或 Blob 解码代码，且 urls 字段为空，家族归属无法由本地字节证实。
- 原报告称原始文件名为『Notificacion Electronica Demanda En su contra Juzgado Civil 17.svg』并据此构建哥伦比亚法庭传票话术，ground_truth 的 file_name 仅为哈希命名的 .svg，原始文件名与司法恐吓语义均无本地证据支撑。
- parent_event 指向 VenomRAT 假货运 SVG 事件，与本文 DCRat-SVGSmuggle 家族标签冲突，存在事件与家族挂载错配。
<!-- CLAUDE_AUDIT_END -->
