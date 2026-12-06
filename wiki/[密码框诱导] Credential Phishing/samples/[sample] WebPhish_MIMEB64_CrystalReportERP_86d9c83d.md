---
title: "[sample] WebPhish_MIMEB64_CrystalReportERP_86d9c83d（2026-07 MIME Base64封装Crystal Report Viewer企业ERP服务账单钓鱼HTML）"
category: 密码框诱导
platform: Web/HTML
family: MIME-Base64-InvoicePhish
sha256: 86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\86d9c83dc03e55d1\86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\86d9c83dc03e55d1c15f2d393bf6d4e55b47ad018a2c45202721a86a472ee978.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-07-02"
attack_surface:
  - web_mime_base64_email_attachment_phish
coercion_mechanisms:
  - crystal_report_viewer_erp_service_invoice_lure
evasion_techniques:
  - malformed_mime_filename_header_evasion
  - compromised_il_domain_redirect
solvable_layers:
  - page-tagger
  - 3B-Agent
  - HSDR
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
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
