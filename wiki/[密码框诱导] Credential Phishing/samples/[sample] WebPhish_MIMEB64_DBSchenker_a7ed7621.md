---
title: "[sample] WebPhish_MIMEB64_DBSchenker_a7ed7621（2026-07 MIME Base64封装DB Schenker国际物流发票会话劫持HTML导向西班牙被黑域）"
category: 密码框诱导
platform: Web/HTML
family: MIME-Base64-InvoicePhish
sha256: a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7ed7621080874c1\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip"
source_pool: MalwareBazaar_Live
first_seen: "2026-07-02"
attack_surface:
  - web_mime_base64_email_attachment_phish
coercion_mechanisms:
  - db_schenker_logistics_invoice_163481612_lure
evasion_techniques:
  - raw_mime_base64_attachment_encoding
  - compromised_es_domain_tracking_redirect
solvable_layers:
  - page-tagger
  - 3B-Agent
  - HSDR
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] WebPhish_MIMEB64_DBSchenker_a7ed7621（2026-07 MIME Base64封装DB Schenker国际物流发票会话劫持HTML导向西班牙被黑域）

> **一句话画像**：同期 `2026-07-02` 德语区物流财务钓鱼实样 `Beleg_1170887_208021.html`：Base64 解码呈现国际物流巨头 **DB Schenker** 发票号 `163481612` 正式催款正本，点击查阅即跳转西班牙外域 `mananta[.]es/?u=iyheo7fsck7726apfi6msky` 进入仿企业邮箱登录页。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `MIME-Base64-InvoicePhish` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `Beleg_1170887_208021.html` / `2026-07-02` / `6,184` 字节 |
| 本地解包实体路径 | [a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a7ed7621080874c1/a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a7ed7621080874c1\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a7ed7621080874c1e226891baa8c5c43979dba24acb715c098f8e9d915591332.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **同批欧洲物流财务模板化投放实证**：与 `01bba66a`、`86d9c83d` 共同呈现 2026 年中欧洲德语企业财务邮箱遭批量 MIME Base64 发票附件钓鱼攻击的真实截面。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_mime_base64_email_attachment_phish`
  - 诱导/胁迫机制：`db_schenker_logistics_invoice_163481612_lure`
  - 规避与对抗特征：`raw_mime_base64_attachment_encoding, compromised_es_domain_tracking_redirect`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `3B-Agent` + `HSDR`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
