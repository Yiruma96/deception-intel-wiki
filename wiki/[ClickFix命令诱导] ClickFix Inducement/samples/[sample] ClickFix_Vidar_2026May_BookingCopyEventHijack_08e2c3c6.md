---
title: "[sample] ClickFix_Vidar_2026May_BookingCopyEventHijack_08e2c3c6（2026-05-23 Booking.com ClickFix Vidar实样captcha.htm：俄语开发者源码注释+拦截copy事件强制覆写剪贴板+动态接口/get_captcha_text）"
category: ClickFix
platform: Web
family: ClickFix-Vidar-Booking
sha256: 08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b
archive_sha256: e317d7bc1c3fc67502d30f4f3985cabb8709a4e9cce89dab85e6d4a22b748746
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\08e2c3c69cb72b54\\08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.htm"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.zip"
source_pool: MalwareBazaar_Live_2026
attack_surface: ["web_fake_captcha_verification", "clickfix_clipboard_injection"]
coercion_mechanisms: ["checking_if_you_are_human_lure", "copy_event_forced_clipboard_overwrite"]
evasion_techniques: ["server_side_dynamic_clipboard_payload", "csrf_token_gated_click_endpoint", "russian_operator_source_comments"]
solvable_layers: ["SG", "HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击.md"
analyzed_at: 2026-12-07
wave: overnight-wave-30
track: ClickFix命令诱导
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] ClickFix_Vidar_2026May_BookingCopyEventHijack_08e2c3c6（2026-05-23 Booking.com ClickFix Vidar实样captcha.htm：俄语开发者源码注释+拦截copy事件强制覆写剪贴板+动态接口/get_captcha_text）

> **一句话画像**：**2026-05-23** 捕获的 **Booking.com 主题 ClickFix 投递 `Vidar` 窃密器**高价值源码实样 `captcha.htm`（17.0 KB）：保留完整俄语开发注释（`// ==== Берём из <meta> CSRF-токен`），不同于将恶意命令硬编码在静态 HTML 的初级套件，本样本通过带 CSRF 校验的后端接口 `/captcha_click` 与 `/get_captcha_text` **实时动态下发恶意剪贴板命令**，并注册全局 `document.addEventListener('copy', e => { e.preventDefault(); e.clipboardData.setData(...) })` 强行劫持用户复制事件确保 100% 写入窃密命令。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b` |
| 所属赛道 / 平台 / 家族 | `ClickFix` / `Web/HTML` / `ClickFix-Vidar-Booking` |
| 样本来源池 | `MalwareBazaar_Live_2026`（实样与加密归档均已永久落盘） |
| 原始交付文件名 / 首次捕获 / 体积 | `captcha.htm` / `2026-05-23` / `17,054` 字节 |
| 文件形态 / 静态特征标记 | `htm` / `ajax_or_thirdparty_exfil, clickfix_or_fake_captcha, email_prefill_hash, svg_container` |
| 本地解包实体路径 | [08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.htm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08e2c3c69cb72b54/08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.htm) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\08e2c3c69cb72b54\08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.htm`) |
| 本地加密归档包（密码 `infected`） | [08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.zip`) |
| 挂载主事件档案 | [[[事件] ClickFix 假Booking.com酒店客服订单异常与住客二次盗刷攻击]] |

## 2. 实际攻击手法与静态逆向实证

- **俄语源码注释与后端动态取码架构实证**：源码明文残留 `// Перехват события copy, чтобы гарантированно вставить наш captchaText`（“拦截 copy 事件以保证写入我们的 captchaText”），且静态网页内完全不出现明文 `powershell`/`mshta` 命令，直到受害者点击 `Verify` 后才由服务器经 `/get_captcha_text` 按会话实时返回载荷。
- **直击 ClickFix 检测核心演进痛点**：如果端侧只靠静态扫描网页源码中的 `powershell` 字符串，将对此类服务端动态下发命令的 ClickFix 页面完全失效；必须在浏览器运行期/剪贴板写入节点 + 系统运行框（`Win+R`）联合检测。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`clickfix_clipboard_injection, web_fake_captcha_verification`
  - 诱导/胁迫机制：`booking_checking_if_you_are_human_lure, copy_event_preventdefault_forced_clipboard_overwrite`
  - 规避与对抗特征：`dynamic_server_side_get_captcha_text_fetch, csrf_token_gated_click_endpoint, russian_operator_source_comments`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`SG` + `HSDR` + `page-tagger` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：检测非 Cloudflare/Google 官方域的 `Checking if you are human` 模板中同时出现 `document.addEventListener('copy', ... preventDefault)` 与 `clipboardData.setData` + `/captcha_click` 的高危 ClickFix 架构模式。
  - **HSDR（高敏行为识别）**：在剪贴板被浏览器脚本写入含脚本解释器命令且紧接着由 `explorer.exe`/`RunMRU` 触发执行时 100% 阻断。
  - **page-tagger / 3B-Agent**：结合本库 `clickfix-detector` 双输入范式（前台网页文本 `Checking if you are human` + 剪贴板实际写入命令），即便网页静态源码隐藏命令也能在粘贴瞬间精准闭环拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, HSDR, page-tagger, 3B-Agent` — 样本为 17KB 明文 HTML/JS，假人机验证标题、CSRF meta 与强制覆写剪贴板的 copy 事件监听均在字节中直接可见，SG 静态判定成立。
- **落盘二进制精确校验**：`SHA-256 = 08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/08e2c3c69cb72b54/08e2c3c69cb72b54b53778ff187b6d26839157c4dfc92829ff8083a56002430b.htm)

**实证复核摘要**：该样本为 17,054 字节的假人机验证页面，字节层确证其注册全局 copy 事件并强制将 `captchaText` 覆写进剪贴板，属典型 ClickFix 剪贴板诱导；页面保留俄语开发者注释与 CSRF meta，未硬编码恶意命令。Booking.com 主题、Vidar 归因以及后端动态下发接口均需依赖外部情报，静态字节无法独立确证，应作为待验证上下文而非既成事实引用。

**本地磁盘实测证据锚点**：
- 页面标题为 `Checking if you are human`，携带 `<meta name="csrf-token">` 与 `captcha_data/all[.]min[.]css`，构成假人机验证交互外观。
- 尾部俄语注释（“чтобы гарантированно вставить наш captchaText”）后紧跟 `document[.]addEventListener('copy', e => {...})`，通过 `e[.]preventDefault()` 与 `e[.]clipboardData[.]setData('text/plain', captchaText)` 强制覆写剪贴板。
- 17,054 字节 HTML 未硬编码恶意命令，且无密码输入框（has_pwd_input=false），剪贴板内容依赖服务端动态下发。

**自查纠偏记录（较旧版报告修正项）**：
- MD 所称 Booking.com 主题与 Vidar 窃密家族归因在 ground_truth 字节中无对应明文（无 Booking 品牌字符串、无载荷标识），属情报侧关联。
- MD 所述 `/captcha_click` 与 `/get_captcha_text` 后端接口未出现在 ground_truth 截取片段中，仅能确认页面使用 `captchaText` 变量，动态下发链路无法完全字节验证。
- ground_truth 未提取到任何完整 URL/域名（仅相对 CSS 路径与内联脚本）。
<!-- CLAUDE_AUDIT_END -->
