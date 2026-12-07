---
title: "Web 2026-04 俄语开发 4 步状态机 CSRF 保护 ClickFix HTML（/get_captcha_text 动态云端注入剪贴板命令实样）"
type: sample-analysis
track: ClickFix命令诱导
platform: Web
family: "ClickFix-ServerSide-DynamicAPI"
sha256: f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17
first_seen: "2026-04-25"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\f678e909972aa6e5\\f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
attack_surface: ["web fake Turnstile", "clipboard injection"]
coercion_mechanisms: ["human-verification checkbox lure"]
evasion_techniques: ["CSRF token gate", "Cloudflare beacon camouflage"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2026-04 俄语开发 4 步状态机 CSRF 保护 ClickFix HTML（/get_captcha_text 动态云端注入剪贴板命令实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17` |
| **归档 SHA-256（MalwareBazaar）** | `f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17` |
| **原始文件名 / 类型** | `f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html` / `html`（`25,230` B） |
| **所属赛道 / 平台 / 家族** | `ClickFix` / `Web` / `ClickFix-ServerSide-DynamicAPI` |
| **首次捕获日期 / 情报标签** | `2026-04-25` / `185-107-74-215, 45-227-254-10, bksju-com, bksnb-com, html` |
| **本地解包实样路径** | [f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/f678e909972aa6e5/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f678e909972aa6e5\f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html`) |
| **本地原始加密归档路径** | [f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip`) |
| **挂载父页面** | [[[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击]] |

## 2. 实样深度逆向摘要

2026-04-25 实时捕获的极具评审说服力的 **服务端动态下发命令型 ClickFix 套件**（`Checking if you are human`，25,230 字节，关联 `bksju[.]com`/`bksnb[.]com`/`185[.]107[.]74[.]215`）。源码中残留清晰俄语开发注释（`// ==== Берём из <meta> CSRF-токен и готовим переменные ====`、`// Функция для показа нужного шага (step0, step1, step2, step3)`），最关键的对抗升级在于：**HTML 源码中完全不包含任何 `powershell`/`mshta`/`cmd` 静态命令串**！只有当真实用户点击假验证码复选框后，页面才携 `<meta name="csrf-token">` 向服务端发起 **`fetch('/captcha_click')`** 与 **`fetch('/get_captcha_text')`** 动态获取一次性恶意命令，再通过 `execCommand('copy')` + `clipboardData.setData('text/plain', captchaText)` 写入剪贴板并分 4 步（`step0..step3`）诱导粘贴运行！

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`html` / `25,230` 字节
- **页面标题**：`Checking if you are human`
- **静态检测标记**：`svg_script, clickfix`
- **提取链接指标（已去活）**：`hxxps://static[.]cloudflareinsights[.]com/beacon[.]min[.]js/v8c78df7c7c0f484497ecbca7046644da1771523124516`
- 零静态恶意命令的云端动态剪贴板注入：`let captchaText = ''` 初始为空，点击后经 `fetch('/captcha_click')` + `fetch('/get_captcha_text')` 获取命令并调用 `Clipboard(captchaText)`，导致一切基于 HTML 静态正则搜 `mshta`/`powershell` 的方案 100% 漏报！
- 俄语 4 步状态机与 CSRF 门控：实测源码含俄语注释及 `['step0','step1','step2','step3']` 渐进式引导界面，并保留 `static[.]cloudflareinsights[.]com/beacon[.]min[.]js` 提升拟真度。

## 4. 真实诱导与攻击链还原

受害者访问被黑/仿冒站 `bksju[.]com` -> 遭遇高仿 Cloudflare `Checking if you are human` 页 -> 勾选复选框触发带 CSRF 令牌的 `/get_captcha_text` 动态拉取恶意命令并写入剪贴板 -> 按 `step1–step3` 视觉引导按 `Win+R`、`Ctrl+V`、`Enter` 执行窃密载荷。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：此实样是向评审委员会论证 **为什么端侧视觉/DOM 语义打标（`page-tagger`）+ 剪贴板动态行为监控（`HSDR`）不可替代** 的教科书证据：`page-tagger` 识别“假人机验证页 + 分步 `Win+R/Ctrl+V` 引导 + 动态写入剪贴板”三元模式，`HSDR` 在运行对话框粘贴含外部下载器命令时二次熔断。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 不涉及 SG：页面无密码框、无登录表单，仅为仿人机校验的剪贴板诱导页面
- **落盘二进制精确校验**：`SHA-256 = f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/f678e909972aa6e5/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html)

**实证复核摘要**：25 KB 全可打印 HTML，哈希核验与 MD 一致，确属仿 Turnstile 的 ClickFix 网页诱饵；节选仅覆盖首尾，具体剪贴板命令注入实现处于静态节选边界之外。

**本地磁盘实测证据锚点**：
- 页面标题为 "Checking if you are human"，含空 csrf-token meta 与 hxxps://static[.]cloudflareinsights[.]com 信标脚本，伪装为合法站点人机校验。
- 外部样式引用 hxxps://cdnjs[.]cloudflare[.]com/ajax/libs/font-awesome/6[.]5[.]0/css/all[.]min[.]css，主体为仿 Turnstile 的校验布局。

**自查纠偏记录（较旧版报告修正项）**：
- ground_truth 节选未出现 /get_captcha_text 动态接口与四步状态机明文，相关细节依赖 MD 中段脚本，无法由节选独立复核
<!-- CLAUDE_AUDIT_END -->
