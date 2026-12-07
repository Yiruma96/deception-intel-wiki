---
title: "[sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86（2026-03-28 仿Booking订单号域bkng-id2958572165912.com.html ClickFix实样：假人机验证剪贴板投毒与surosystem[.]net外传）"
category: ClickFix
platform: Web
family: ClickFix-Booking-FakeCaptcha
sha256: df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e
archive_sha256: d5abb20305ac39749e204085193add54eff7839031ee07e8849c90d8b8dc1b8e
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\df31bc8662984ef8\\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["clickfix_clipboard_injection", "fake_human_verification_page"]
coercion_mechanisms: ["fake_captcha_completion_lure"]
evasion_techniques: ["no_cache_meta_headers", "contextmenu_suppression"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
analyzed_at: 2026-12-07
wave: overnight-wave-36
track: ClickFix命令诱导
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] ClickFix_Booking_2026Mar_BkngIdDomain_Surosystem_df31bc86（2026-03-28 仿Booking订单号域bkng-id2958572165912.com.html ClickFix实样：假人机验证剪贴板投毒与surosystem[.]net外传）

> **一句话画像**：**2026-03-28** 捕获的另一典型 **Booking.com 酒店客诉 ClickFix 实样**（文件名即仿冒域名 **`bkng-id2958572165912.com.html`**，19.8 KB，关联 `surosystem[.]net`）：利用缩写 `bkng-id<订单编号>` 模拟 Booking 订单核验链接，页面显式配置 `no-cache, no-store, must-revalidate` 抑制缓存留证，并以 `Checking if you are human` 触发剪贴板命令投毒诱骗酒店前台在终端执行。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Web/HTML` / `ClickFix-Booking-FakeCaptcha` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `bkng-id2958572165912.com.html` / `2026-03-28` / `19,821` 字节 |
| 网页形态 / 标题 / 特征标记 | `html` / `Checking if you are human` / `clickfix_clipboard, svg_container, form_exfil` |
| 本地解包实体路径 | [df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/df31bc8662984ef8/df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\df31bc8662984ef8\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html`) |
| 本地加密归档包（密码 `infected`） | [df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.zip`) |
| 挂载主事件档案 | [[[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT]] |

## 2. 实际攻击手法与静态逆向实证

- **连同 Wave 30（`08e2c3c6`）与同波（`91132067`）形成三份 2026 Booking.com ClickFix 实样集群**：全面覆盖 3 月至 5 月该垂直行业高发 ClickFix 攻击的真实模板变体。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_clipboard_injection, web_fake_captcha_verification`
  - 诱导/胁迫机制：`booking_order_id_domain_checking_human_lure`
  - 规避与对抗特征：`booking_abbreviated_order_domain_bkng_id_spoof, no_cache_anti_archiving_meta_headers`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：拦截 `bkng-id*` 缩写仿冒域 + `Checking if you are human` + 剪贴板写入原语。
  - **HSDR（高敏行为识别）**：在剪贴板命令进入 `Win+R` / 终端执行时实时阻断。
  - **page-tagger / 3B-Agent**：精准识别 Booking 酒店后台客诉链路中的假人机校验命令诱骗。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 明文 HTML 完整保留假验证组件类名、no-store 元标签与 copy 事件处理，SG 可稳定提取模板级静态特征，故保留。
- **落盘二进制精确校验**：`SHA-256 = df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/df31bc8662984ef8/df31bc8662984ef8204c422a2f99cd2480dac2c998058181dde3f4dfcfc0558e.html)

**实证复核摘要**：该 19,821 字节 HTML 以 `Checking if you are human` 假人机验证为诱饵，配套 .verify-main/.verify-verify-button/.checkbox-window 组件、no-store 缓存抑制、右键屏蔽与全局 copy 事件劫持，尾部日志明确 command 已写入剪贴板，页面层 ClickFix 剪贴板投毒机制可字节证实。原 MD 所称 bkng-id2958572165912[.]com 仿冒订单域、surosystem[.]net 外传及 form_exfil 在 ground_truth 中均无对应 URL 或表单字段（urls 为空、has_pwd_input 为 false），应降级为未证实主张。结论仍维持 ClickFix 假验证页面归类，但证据链须以页面结构与剪贴板行为为准重写。

**本地磁盘实测证据锚点**：
- 实体为 19,821 字节 HTML（SHA-256 df31bc86…c0558e），`<title>Checking if you are human</title>`，含 .verify-main、.verify-verify-button、.checkbox-window 假人机验证组件。
- meta 头显式设置 no-cache, no-store, must-revalidate、Pragma: no-cache、Expires: 0，明确抑制浏览器缓存留证。
- 尾部脚本在全局 copy 事件中记录 `command set to clipboard`，并对 contextmenu 执行 preventDefault，剪贴板投毒与右键屏蔽可字节证实。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 标题所称仿冒域 bkng-id2958572165912[.]com 与关联 surosystem[.]net 未出现在 ground_truth 的 urls（为空）或片段中，外联与外传链路未获字节证实。
- 原 MD 特征标记含 form_exfil，但 ground_truth 的 has_pwd_input 为 false，且无表单 action 或外传 URL，表单窃密说法缺乏实测支撑。
- 原始交付文件名 bkng-id2958572165912.com.html 与 2026-03-28 捕获时间仅见 MD，磁盘实体为哈希名，无法核验。
<!-- CLAUDE_AUDIT_END -->
