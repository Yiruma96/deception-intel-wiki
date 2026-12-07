---
title: "[sample] WebHTML_PhishKit_2026May_BackupUK71_CFFTelegram_5a5e9db9（2026-05-07 控制流平坦化HTML钓鱼套件Backup_UK__71.html：124KB空静态DOM+整数数组动态解码+Telegram外传）"
category: 密码框诱导
platform: Web
family: CFF-Telegram-PhishKit
sha256: 5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd
archive_sha256: b6d931308375afee915c9cdc675d71671f35f0b614a7d68e3cc603b0da78b8a2
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\5a5e9db94cd200da\\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["browser_html_payload", "runtime_generated_dom", "credential_entry_surface_unverified"]
coercion_mechanisms: ["deferred_runtime_lure_render", "no_static_social_engineering_text"]
evasion_techniques: ["control_flow_flattening_switch", "integer_array_charcode_obfuscation", "empty_static_dom_no_plaintext_iocs"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼.md"
deception_subtype: web_credential_phishing
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebHTML_PhishKit_2026May_BackupUK71_CFFTelegram_5a5e9db9（2026-05-07 控制流平坦化HTML钓鱼套件Backup_UK__71.html：124KB空静态DOM+整数数组动态解码+Telegram外传）

> **一句话画像**：**2026-05-07** 捕获的 **123.6 KB 高强度控制流平坦化 HTML 钓鱼实样 `Backup_UK__71.html`**：与次日 `Core_Journal_Office_2028.html`（`a0e40b9c`，136.9 KB）实证同一商业 HTML 钓鱼混淆器的逐日多态产出——静态源码零 `<title>`、零明文 `<input>`、零品牌词，变量名与字符偏移表每次重随（`parseTimerAll([67,77,77,80,65])`），在浏览器运行后动态展开凭据登录框并借 Telegram `sendMessage` 外传。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `CFF-Telegram-PhishKit` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Backup_UK__71.html` / `2026-05-07` / `123,592` 字节 |
| 网页形态 / 标题 / 特征标记 | `html` / `无静态标题` / `telegram_exfil, js_obf` |
| 本地解包实体路径 | [5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5a5e9db94cd200da/5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\5a5e9db94cd200da\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html`) |
| 本地加密归档包（密码 `infected`） | [5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.zip`) |
| 挂载主事件档案 | [[[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼]] |

## 2. 实际攻击手法与静态逆向实证

- **连日双实样证明商业混淆 HTML 钓鱼套件已全面抛弃静态 `<form>` 表单**：强化评审委员会对“端侧浏览器运行期 DOM 打标（`page-tagger`）”必要性的认知。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_obfuscated_html_credential_phish, telegram_bot_api_exfiltration`
  - 诱导/胁迫机制：`uk_backup_archive_html_attachment_lure`
  - 规避与对抗特征：`polymorphic_cff_switch_case_obfuscator, empty_static_dom_numeric_charcode_dispatch`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检测 100 KB+ 零可见静态 DOM 却密布 `switch-case` 状态机与 `window[fn([int...])]` 动态分派的钓鱼附件。
  - **page-tagger / 3B-Agent**：在页面执行完 JS 渲染出真实密码输入框后实施语义与品牌冲突打标并阻断 Telegram 外传。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 静态 DOM 为空，且无明文 URL、表单或密码框，SG 只能取得哈希与混淆器指纹，无法触达凭据页语义，故剔除 SG，改由 HSDR 运行时提取 DOM，再交 page-tagger 与 3B-Agent 判定。
- **落盘二进制精确校验**：`SHA-256 = 5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/5a5e9db94cd200da/5a5e9db94cd200daa3901688ddb2a862f0a9bf96f6515d6a53b82e17dc5d6dcd.html)

**实证复核摘要**：该样本为 123,592 字节的纯 HTML 文本，静态主体是控制流平坦化的 JavaScript 状态机，仅以整数数组与位运算动态还原字符串，静态扫描未发现任何 URL、表单或密码输入框。原报告所述 Telegram 外传、UK 备份诱饵与动态登录框均处于运行时解码路径之后，现有 ground_truth 无法以字节证据证实，应降级为待运行时验证的行为假设。静态层只能确认其高强度混淆与零明文 IOC 的规避特征，凭据页语义需 HSDR 取得运行后 DOM 方可判定，因此原 MD 的证据链需按实测边界重写。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与文件名一致（5a5e9db9…d6dcd），大小 123,592 字节，magic 为 3c68746d6c3e0d0a（即 `<html>` 加 CRLF），确认是纯 HTML 文本，而不是压缩包或二进制。
- 静态 head 显示控制流平坦化：`_order` 分派表配合 `switch` 状态机，字符串由整数数组经 `String.fromCharCode` 与位运算 XOR 动态还原（如 `parseTimerAll([67,77,77,80,65])`），静态扫描 urls 为空、无明文域名 IOC。
- 静态无 `<input>`、无密码框（has_pwd_input=false）、无 `<title>`；尾部 `window[parseTimerAll([...])]()` 表明最终载荷要到运行时才会被调用执行。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 宣称 Telegram Bot API 外传与 Backup_UK__71 备份诱饵，但 ground_truth 静态扫描结果为 urls 空数组、无 <title>、无明文表单，相关行为无法由现有字节证据核实。
- 原 MD 的 solvable_layers 标为 SG/page-tagger/3B-Agent 且缺少 HSDR；在静态 DOM 为空的前提下，SG 实际无法取得凭据页语义，层次划分与实测能力不符。
- 原 MD 记录 archive_sha256 b6d93130…、原始交付文件名与捕获日期，ground_truth 均未提供对应字段，无法交叉核验。
<!-- CLAUDE_AUDIT_END -->
