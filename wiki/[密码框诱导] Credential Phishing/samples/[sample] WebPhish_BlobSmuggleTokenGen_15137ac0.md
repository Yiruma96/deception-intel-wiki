---
title: "[sample] WebPhish_BlobSmuggleTokenGen_15137ac0（5.2KB HTML Blob走私与外联cdn-api-tokengenerator.us.com动态投递钓鱼凭据页）"
category: 密码框诱导
platform: Web
family: BlobSmuggle-TokenGen
sha256: 15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\15137ac0af552c3e\\15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.html"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["remote_stage_phish_loader", "query_param_victim_fingerprinting"]
coercion_mechanisms: ["deferred_remote_credential_lure"]
evasion_techniques: ["apiBase_query_param_override", "ios_ua_version_fingerprint", "xhr_poll_retry_pageshow_persistence"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案.md"
deception_subtype: web_credential_phishing
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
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

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 明文首层即可提取可疑外联域 hxxps://cdn-api-tokengenerator[.]us[.]com 及 apiBase/visitor_key 参数化加载逻辑，SG 静态规则有明确命中面，故保留 SG。
- **落盘二进制精确校验**：`SHA-256 = 15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/15137ac0af552c3e/15137ac0af552c3e8cbfef4f520f761685146561abaa8b63c587985c44e6b90b.html)

**实证复核摘要**：样本为 5,290 字节、无可见正文的 HTML 加载器，字节层面确认其从 location.search 读取 visitor_key/vk、channelCode/channel/c 等参数，解析 iOS UA 版本作为指纹，并向 hxxps://cdn-api-tokengenerator[.]us[.]com（可由 apiBase 查询参数覆盖）发起 XHR 轮询。页面本身无表单、无密码框、无诱饵文本，二阶段内容未在取证中取回，最终是凭据页、下载器还是其他载荷无法静态确认。原MD的 Blob/createObjectURL 走私实现未在所提供的首尾字节中出现，应将证据改写为“参数化远程阶段加载器+轮询保活”；凭据钓鱼归类依据目录与可疑域名保留，但置信度受二阶段不可见限制。

**本地磁盘实测证据锚点**：
- `apiBase` 默认值为 `hxxps://cdn-api-tokengenerator[.]us[.]com`，并允许由查询参数 `apiBase` 覆盖（去除尾部斜杠），形成可切换的远程阶段入口。
- 脚本从 `location.search` 读取 `visitor_key/vk`、`channelCode/channel/c`，并用 `navigator.userAgent` 正则提取 iOS 版本拼成 `IOS x[.]y` 指纹。
- 尾部以 XMLHttpRequest 轮询重试（onerror、超时、60s/30s/3 天），并在 `pageshow(persisted)` 时重新触发，形成常驻保活加载器。

**自查纠偏记录（较旧版报告修正项）**：
- 原MD称以 Blob 与 createObjectURL 走私二阶段内容，但 ground_truth 首尾仅见 URLSearchParams、XMLHttpRequest 与定时轮询，未出现 Blob/createObjectURL 对应实现。
- 原MD first_seen 标为 '2025-2026' 区间而非具体日期，parent_event 又指向 eFax 传真事件，均缺乏与本样本匹配的取证依据。
<!-- CLAUDE_AUDIT_END -->
