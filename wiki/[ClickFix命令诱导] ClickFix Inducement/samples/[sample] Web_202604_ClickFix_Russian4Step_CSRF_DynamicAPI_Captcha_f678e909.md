---
title: "Web 2026-04 俄语开发 4 步状态机 CSRF 保护 ClickFix HTML（/get_captcha_text 动态云端注入剪贴板命令实样）"
type: sample-analysis
track: "ClickFix"
platform: "Web"
family: "ClickFix-ServerSide-DynamicAPI"
sha256: "f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17"
first_seen: "2026-04-25"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\f678e909972aa6e5\f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.html"
local_archive_path: "C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip"
parent_page: "[事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击.md"
attack_surface: ["Web-ClickFix-FakeCaptcha", "Web-Dynamic-Clipboard-Injection"]
coercion_mechanisms: ["checking-if-you-are-human-turnstile-impersonation", "four-step-guided-winr-paste-coaching"]
evasion_techniques: ["server-side-dynamic-payload-fetch-zero-static-cmd", "csrf-token-anti-crawler-gate", "dual-execcommand-clipboarddata-fallback", "cloudflare-beacon-legitimacy-camouflage"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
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
