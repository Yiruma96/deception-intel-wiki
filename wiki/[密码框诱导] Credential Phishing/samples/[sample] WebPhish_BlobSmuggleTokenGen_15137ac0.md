---
title: "[sample] WebPhish_BlobSmuggleTokenGen_15137ac0（5.2KB HTML Blob走私与外联cdn-api-tokengenerator.us.com动态投递钓鱼凭据页）"
category: 密码框诱导
platform: Web/HTML
family: BlobSmuggle-TokenGen
sha256: 15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b
sample_on_disk: true
local_sample_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15137ac0af552c3e\15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.html"
local_archive_path: "c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface:
  - browser_blob_html_smuggling
  - dynamic_remote_token_phish_loader
coercion_mechanisms:
  - zero_visible_text_silent_blob_phish_render
evasion_techniques:
  - createobjecturl_blob_dom_assembly
  - remote_cdn_api_tokengenerator_stage
solvable_layers:
  - SG
  - HSDR
  - page-tagger
parent_event: "[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
---

# [sample] WebPhish_BlobSmuggleTokenGen_15137ac0（5.2KB HTML Blob走私与外联cdn-api-tokengenerator.us.com动态投递钓鱼凭据页）

> **一句话画像**：5.29 KB 无可见正文 HTML 走私加载器：客户端通过 `Blob` 与 `createObjectURL` 动态构造二阶段内容，并经 `fetch`/`XHR` 对接冒充 API 服务的 `cdn-api-tokengenerator[.]us[.]com` 拉取按受害者定制的凭据收集页或走私文件。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `BlobSmuggle-TokenGen` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.html` / `2025-2026` / `5,290` 字节 |
| 静态脚本与结构特征 | `blob_smuggle, form_xhr` |
| 本地解包实体路径 | [15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.html](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15137ac0af552c3e/15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.html) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\15137ac0af552c3e\15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **零可见文本 + API 域名伪装实证**：静态 HTML 主体无任何钓鱼品牌关键词，彻底躲避邮件文本正则，须待浏览器 DOM 还原时由 `page-tagger + HSDR` 协同捕获。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`browser_blob_html_smuggling, dynamic_remote_token_phish_loader`
  - 诱导/胁迫机制：`zero_visible_text_silent_blob_phish_render`
  - 规避与对抗特征：`createobjecturl_blob_dom_assembly, remote_cdn_api_tokengenerator_stage`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。
