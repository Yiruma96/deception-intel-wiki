---
title: "[sample] WebPhish_MIMEB64_CrystalReportERP_86d9c83d（2026-07 MIME Base64封装Crystal Report Viewer企业ERP服务账单钓鱼HTML）"
category: 密码框诱导
platform: Web
family: MIME-Base64-InvoicePhish
sha256: 86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\86d9c83dc03e55d1\\86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-07-02"
attack_surface: ["mime_base64_html_email_attachment", "fake_erp_service_invoice_lure"]
coercion_mechanisms: ["fake_service_invoice_payment_urgency"]
evasion_techniques: ["malformed_mime_header_at_sign", "base64_encoded_html_body", "gateway_parser_confusion"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebPhish_MIMEB64_CrystalReportERP_86d9c83d（2026-07 MIME Base64封装Crystal Report Viewer企业ERP服务账单钓鱼HTML）

> **一句话画像**：伪装企业财务软件 **Crystal Report Viewer** 导出账单的 `404-2252493_Servicerechnung.html`：外层 MIME 头刻意夹带畸形参数 `name@4-2252493_Servicerechnung.html` 干扰网关解析，解码内文以德语服务账单引流至以色列外域 `shimritelisha[.]co[.]il/?u=wj25zpzdu7azpkiplswil5y` 窃密。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `MIME-Base64-InvoicePhish` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `404-2252493_Servicerechnung.html` / `2026-07-02` / `5,155` 字节 |
| 本地解包实体路径 | [86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/86d9c83dc03e55d1/86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\86d9c83dc03e55d1\86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **畸形 MIME 头 + ERP 报表伪装实证**：在真实企业财务场景中伪造 SAP/Crystal Reports 导出视图极具迷惑性，需由浏览器端 `page-tagger` 识别跳转链域名背离。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_mime_base64_email_attachment_phish`
  - 诱导/胁迫机制：`crystal_report_viewer_erp_service_invoice_lure`
  - 规避与对抗特征：`malformed_mime_filename_header_evasion, compromised_il_domain_redirect`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 样本为纯文本 MIME 头 + Base64 封装的 XHTML 诱饵，无编译产物或加密不透明载荷，SG 静态层缺少可分析二进制对象，故剔除 SG 而保留 HSDR、page-tagger、3B-Agent。
- **落盘二进制精确校验**：`SHA-256 = 86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/86d9c83dc03e55d1/86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.html)

**实证复核摘要**：实测落盘物为 5,155 字节纯文本 MIME 封装，SHA-256 与报告一致，外层以畸形 @ 替代 = 构造 name/filename 参数，随后的 Base64 主体解码为 XHTML 1.0 Transitional 页面并呈现水晶报表样式的德语企业服务账单。ground_truth 提取的 urls 为空且无密码输入控件，尾段仅见 BRUNO Flanzen-Export GmbH & Co. KG 等企业文案与 js/dhtmllib/ 相对路径，故原报告所称的以色列外域跳转与凭证窃密在字节层面无法证认。可确认的静态事实仅限“MIME Base64 封装 + 畸形头干扰解析 + ERP 服务账单诱饵文本”这一投递形态，后续钓鱼/窃密环节属未验证推断，样本中的诱骗意图需在更完整解包后重新取证。

**本地磁盘实测证据锚点**：
- 落盘实样 SHA-256 为 86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978、体积 5,155 字节，magic 首字节 436f6e74656e742d（"Content-"），证明其为纯文本 MIME 封装而非原生 HTML。
- 外层头以 name@4-2252493_Servicerechnung[.]html、filename@… 的畸形 @ 分隔替代 =，其后 Base64 串以 PCFET0NUWVBFIGh0bWw 起始，解码即 <!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" …>。
- ground_truth 中 urls=[]、has_pwd_input=false；尾段 Base64 解码仅见 BRUNO Flanzen-Export GmbH & Co. KG 等德语企业账单文案与 js/dhtmllib/image 相对路径，未出现可验证外域跳转或密码输入控件。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 声称解码内文引流至 hxxps://shimritelisha[.]co[.]il/?u=wj25zpzdu7azpkiplswil5y，但 ground_truth 中 urls 为空数组，该域名/外链在实测字节中完全无法验证，应作为未经证实 IOC 剔除。
- 原 MD 将样本归入“密码框诱导”，但 ground_truth 的 has_pwd_input=false，且片段中未见任何假密码框、登录表单或凭证收集控件。
- MIME 参数实际为 name@4-2252493_Servicerechnung[.]html / filename@…（@ 替代 =），附件名应为 4-2252493_Servicerechnung.html，与 MD 标题中的 404-2252493_Servicerechnung.html 存在读取歧义。
<!-- CLAUDE_AUDIT_END -->
