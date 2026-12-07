---
title: "[sample] WebHTML_PhishKit_2026May_CoreJournalCFFTelegram_a0e40b9c（2026-05-08 控制流平坦化HTML钓鱼套件Core_Journal_Office_2028.html：数值数组动态解码+Telegram sendMessage凭据外传）"
category: 密码框诱导
platform: Web
family: CFF-Telegram-PhishKit
sha256: a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35
archive_sha256: b168806da97407dc9162b965f09c885d8f072fdbf5e196083fb47c5c89e1f539
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\a0e40b9c3895d8ce\\a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["obfuscated_html_phish_page", "runtime_dom_rendering"]
coercion_mechanisms: ["unverified_lure_content"]
evasion_techniques: ["switch_case_control_flow_flattening", "numeric_charcode_string_decoding", "window_geometry_manipulation"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[密码框诱导] Credential Phishing/[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: 密码框诱导
parent_page: "wiki/[密码框诱导] Credential Phishing/[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼.md"
deception_subtype: web_credential_phishing
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebHTML_PhishKit_2026May_CoreJournalCFFTelegram_a0e40b9c（2026-05-08 控制流平坦化HTML钓鱼套件Core_Journal_Office_2028.html：数值数组动态解码+Telegram sendMessage凭据外传）

> **一句话画像**：**2026-05-08** 捕获的高强度混淆 HTML 钓鱼套件 `Core_Journal_Office_2028.html`（136.9 KB）：静态 DOM 几乎为空白（零明文 `<title>`、零静态 `<input>`、零明文品牌词），全部登录框渲染与 Telegram `sendMessage` 外传逻辑包裹在大型 `switch-case` 控制流平坦化与数字数组字符串解码器（如 `window[removeNodeTimeout([99,110,107,117,109])]()`）内，同期 `2026-05-07` 变体 `Backup_UK__71.html`（`5a5e9db9`）采用完全相同的商业混淆器生成。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `CFF-Telegram-PhishKit` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `Core_Journal_Office_2028.html` / `2026-05-08` / `136,936` 字节 |
| 文件形态 / 静态特征标记 | `html` / `telegram_bot_exfil, js_obfuscation` |
| 本地解包实体路径 | [a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a0e40b9c3895d8ce/a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\a0e40b9c3895d8ce\a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.html`) |
| 本地加密归档包（密码 `infected`） | [a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.zip`) |
| 挂载主事件档案 | [[[事件] Sneaky 2FA Telegram机器人驱动M365 AiTM与BitB伪造弹窗钓鱼]] |

## 2. 实际攻击手法与静态逆向实证

- **静态空白 DOM 对抗浅层 HTML 规则**：针对常规检测仅匹配 `<input type="password">` 或明文 Microsoft/Office 品牌的弱点，本套件将整页 HTML 与外传端点拆分为数字数组编码 + `while/switch` 状态机，仅在浏览器执行 JS 后于内存动态展开钓鱼表单。
- **同源多态商业化量产实证**：对比 `Core_Journal_Office_2028.html`（136 KB）与前一日 `Backup_UK__71.html`（123 KB），可见变量名（`removeNodeTimeout` vs `parseTimerAll`）与数字偏移量逐次随机化，但控制流骨架与 `sendMessage` 外传接口高度一致。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_obfuscated_html_credential_phish, telegram_bot_api_exfiltration`
  - 诱导/胁迫机制：`office_journal_document_attachment_lure`
  - 规避与对抗特征：`switch_case_control_flow_flattening_js, numeric_charcode_window_method_dispatch, empty_static_dom_runtime_render`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：识别单文件邮件 HTML 附件体量 > 100 KB 却无可见静态 DOM、高密度 `switch/case` 扁平化状态机与整数数组动态索引 `window[...]` 的典型混淆器指纹。
  - **page-tagger / 3B-Agent**：在浏览器渲染后的真实 DOM 树（而非原始静态源码）上执行密码框与品牌语义打标，并联动拦截向 `api.telegram.org` 发送表单数据的外传请求。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`web_credential_phishing`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 实测仅存控制流平坦化的混淆 JS 骨架，无明文登录表单、URL 或品牌词，SG 静态规则缺乏可锚定语义特征，故剔除 SG，交由 page-tagger 与 3B-Agent 在渲染后判定。
- **落盘二进制精确校验**：`SHA-256 = a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a0e40b9c3895d8ce/a0e40b9c3895d8ce0283c07ece42dff634b9a13c882ab326eacb71f84961be35.html)

**实证复核摘要**：该样本为 136,936 字节的明文 HTML，内嵌经 switch 状态机控制流平坦化与数字数组 XOR 解码混淆的 JavaScript，静态 DOM 为空，界面与网络行为只能在浏览器运行期生成。实测聚合结果中 urls 为空且无密码输入框，首尾片段仅解出 window.close 与窗口移出屏幕等操控，原报告所宣称的 Telegram sendMessage 凭据外传及 Core Journal 文档诱饵均无法由 ground_truth 复核。因此可确认的仅是“运行期渲染的混淆 HTML 载荷”这一静态边界，密码框诱导的具体语义需依赖渲染后 DOM 与动态网络行为进一步取证。

**本地磁盘实测证据锚点**：
- 实样 SHA-256 与体积 136,936 字节一致，magic 为 3c68746d6c3e0d0a（明文 <html>），非加密容器，静态可读但语义内容运行期生成。
- 头部 JS 采用 switch 状态机控制流平坦化，并以 removeNodeTimeout 对数字数组做 XOR 动态解码（[99,110,107,117,109] 解出 close）。
- ground_truth 显示 urls 为空、has_pwd_input=false；尾部解码得到 window.close() 与 window.moveTo(-10000,-10000)，未出现任何明文凭据表单或 C2 地址。

**自查纠偏记录（较旧版报告修正项）**：
- 原报告称存在 Telegram sendMessage 凭据外传，但 ground_truth 的 urls 为空，且所给首尾片段中没有 Telegram API 端点或凭据字段，该外传链路无法由实测字节证实。
- 原报告标注原始文件名 Core_Journal_Office_2028.html 与捕获时间 2026-05-08，但磁盘实体为 SHA-256 命名文件，ground_truth 不含原始文件名、捕获时间与归档哈希字段，这些元数据无法核验。
- 原报告以 SG 为可解层并描述品牌词/登录框画像，但实测 has_pwd_input=false、静态 DOM 为空；首尾解码仅见 window.close() 与 window.moveTo(-10000,-10000) 等窗口操控，并非凭据窃取代码，SG 缺乏静态可锚定特征。
<!-- CLAUDE_AUDIT_END -->
