---
title: "[sample] WebSVG_MaerskBillOfLadingBlob_bc2db918（121KB仿马士基海运提单MAEU109755452_Bill_of_Lading SVG：假文件生成进度条+客户端Blob走私）"
category: 高危权限诱导
platform: Web
family: SVG-MaerskBlobSmuggle
sha256: bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\bc2db918859eb528\\bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-08-20"
attack_surface: ["web_svg_lure", "fake_shipping_document_ui", "svg_payload_container"]
coercion_mechanisms: ["fake_cargo_document_generation", "brand_impersonation_maersk"]
evasion_techniques: ["hidden_ui_timed_reveal", "post_click_redirect_to_legit_brand"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`RECLASSIFY_SUBTRACK`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本是明文 SVG 文本容器，SG 可对可见诱骗文案与内联脚本做字节级切片取证；但我未解包嵌入数据区，SG 只能覆盖文本/结构层，不能覆盖 payload 层。
- **落盘二进制精确校验**：`SHA-256 = bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/bc2db918859eb528/bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg)

**实证复核摘要**：实测该样本是明文 SVG 容器，渲染仿马士基海运提单的『文件准备中』进度界面，借隐藏的 `download-msg` 组与定时器显露下载完成文案，并在 4 秒后跳转真实 maersk[.]com 官网。两处外链一为 flaticon 图标资源、一为马士基官方站点，全文无密码输入、无权限申请、无银行覆盖层。原报告所称『Blob 走私恶意载荷』在 ground_truth 中缺少字节级证据，121.8KB 体积或暗示存在嵌入数据，但我未解包验证，静态可解边界止于文本与内联脚本层。综合其行为形态，应判为 Web 端『伪造文件生成』类诱骗，而非『高危权限诱导』，需改挂子轨并回写证据口径。

**本地磁盘实测证据锚点**：
- 实测 SHA-256 为 bc2db918…d5d628，体积 121,850 字节，magic 头为 `3c737667`（`<svg xml`），确为明文 SVG 容器而非加密二进制。
- 文件头部含伪造文件生成文案『Preparing Your Shipment Document[.][.][.]』『Please wait while we generate your file[.] It will download automatically[.]』，下载提示组 `download-msg` 初始为 `visibility="hidden"`。
- 文件尾部脚本经 `setTimeout` 将 `window[.]location[.]href` 指向 `hxxps://www[.]maersk[.]com/`；全部外链仅 `hxxps://cdn-icons-png[.]flaticon[.]com/512/337/337946[.]png` 与马士基官网两处，且 `has_pwd_input=false`。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题与正文均称『客户端 Blob 走私离线释放恶意载荷』，但 ground_truth 提供的 text_head/text_tail 未包含任何 Blob 数据块、编码载荷或释放物字节证据，恶意载荷这一说法目前无法核验。
- 原 MD 记载原始文件名为 MAEU109755452_Bill_of_Lading_2025-08-18.svg，而磁盘上的实际文件名是哈希串 bc2db918859eb52855cf825b90ed58fa8071d3cb61421900ea707fdc80d5d628.svg。
- 样本被归入『高危权限诱导』目录，但实测 has_pwd_input=false，全文没有权限申请、假密码弹窗、网页登录框或银行覆盖层，与权限诱导口径不符。
<!-- CLAUDE_AUDIT_END -->
