---
title: "[sample] ClickFix_CloudflareWinR_2425a3ad（2026-09-06 俄语开发者注释多语言假Cloudflare Win+R剪贴板命令诱导页）"
category: ClickFix
platform: Windows
family: ClickFix-Cloudflare
sha256: 2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c
first_seen: 2026-09-06
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] 假Cloudflare Turnstile人机验证倒计时弹窗诱按Win+R粘贴执行StealC.md"
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\2425a3adb4c10c34\\2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip"
attack_surface: ["clipboard_hijack", "win_r_command_lure"]
coercion_mechanisms: ["fake_cloudflare_verification", "multilingual_lure"]
evasion_techniques: ["favicon_api_brand_spoofing", "hidden_command_config"]
solvable_layers: ["page-tagger", "HSDR", "3B-Agent"]
tags: [实测在野样本, 个案逆向剖析, ClickFix, ClickFix-Cloudflare]
created: 2026-12-06
updated: 2026-12-06
track: ClickFix命令诱导
source_pool: live_malwarebazaar
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] 假Cloudflare Turnstile人机验证倒计时弹窗诱按Win+R粘贴执行StealC.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# [sample] ClickFix_CloudflareWinR_2425a3ad（2026-09-06 俄语开发者注释多语言假Cloudflare Win+R剪贴板命令诱导页）

> **一句话核心结论**：2026-09-06 捕获的 24.5 KB 多语言 ClickFix 钓鱼页（保留俄语作者注释 `НАСТРОЙКА КОМАНДЫ (СКРЫТАЯ)`），借 Google Favicon 接口动态盗用 Cloudflare 图标，伪造人机验证诱导受害者按 `Win + R` 粘贴执行落地临时文件再拉起隐藏窗口 PowerShell 远控下载链。

## 1. 样本基础信息与本地实体落盘索引

| 维度 | 实测核验值 |
| --- | --- |
| SHA-256 | `2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c` |
| 威胁家族 / 平台 | **ClickFix-Cloudflare** / Web/Windows |
| 捕获日期（MalwareBazaar） | `2026-09-06` |
| 归属主线 / 挂接母页 | ClickFix / [[[事件] 假Cloudflare Turnstile人机验证倒计时弹窗诱按Win+R粘贴执行StealC]] |
| 原始样本名 / 体积 | `index.html` / `24,538` 字节 |
| 本地样本实体路径 | [2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.html](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2425a3adb4c10c34/2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\2425a3adb4c10c34\2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.html`) |
| 本地加密归档包（密码 `infected`） | [2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.zip`) |

## 2. 实测逆向证据与攻击手法剖析

- **开发溯源与多语言套件化**：HTML 声明 `<html lang="ru">`，脚本内保留俄语配置节注释 `НАСТРОЙКА КОМАНДЫ (СКРЫТАЯ)`（意为“隐藏命令配置”）以及结构化 `I18N` 词典，证明其为面向全球用户的商用化 ClickFix 模板。
- **零本地素材高仿品牌**：直接借用合法 `google[.]com/s2/favicons?sz=128&domain=cloudflare.com` 与 FontAwesome CDN 渲染 Cloudflare 安全验证视觉元素，降低静态图像哈希匹配度。
- **典型剪贴板命令投毒与两段落地**：页面引导 `"Press & hold the Windows Key + R"` 完成“CAPTCHA 验证”，在后台 `CONFIG.command` 中配置隐蔽命令行（将远端下载指令先转存至 `%temp%\a.txt`，再借隐藏窗口 PowerShell 读取并执行，指向恶意域 `installjournaltrace[.]nocheat[.]sbs`），规避单行直连命令行检测规则。

## 3. 端侧分层检测适配性评估（SG / HSDR / page-tagger / 3B-Agent）

| 检测层 | 命中能力与依据 | 覆盖判断 |
| --- | --- | --- |
| `page-tagger` | 识别假 Cloudflare 验证页出现 `Windows Key + R` 快捷键教学与剪贴板/命令配置块 | **直接命中** |
| `HSDR` | 监测剪贴板写入高敏命令后短时间内 `explorer.exe`（Win+R）拉起 `cmd`/隐藏窗口 PowerShell | **直接命中** |
| `3B-Agent` | 结合剪贴板静态分析与前台“人机验证”网页文本语义直接阻断 ClickFix 攻击 | **直接命中** |

## 4. 评审委员会统计归类标签

- **攻击面（`attack_surface`）**：`web_clickfix_clipboard_hijack`, `windows_run_dialog_social_engineering`
- **胁迫/诱骗机制（`coercion_mechanisms`）**：`fake_cloudflare_human_verification`, `step_by_step_win_r_keyboard_coaching`, `multi_language_i18n_adaptation`
- **对抗规避手法（`evasion_techniques`）**：`spoofed_google_favicon_api_brand_icon`, `hidden_temp_file_staged_powershell_exec`, `clipboard_command_obfuscation`
- **可解决分层（`solvable_layers`）**：`page-tagger`, `HSDR`, `3B-Agent`

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`page-tagger, HSDR, 3B-Agent` — GT 摘录中命令仅以 CONFIG.command 占位而未见展开的明文命令串，故不列 SG，仅页面文本与主机粘贴/Run 行为层可解。
- **落盘二进制精确校验**：`SHA-256 = 2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/2425a3adb4c10c34/2425a3adb4c10c341cc4ffd9f05d04e819975409b3bcc85b92152ccfdeceb79c.html)

**实证复核摘要**：24,538 字节全可读 HTML 仿安全验证页，实测在 copy 事件中将 CONFIG.command 写入剪贴板，符合 ClickFix 剪贴板诱导；静态全文可读，未见二进制载荷。

**本地磁盘实测证据锚点**：
- GT 显示页面在 document 的 copy 事件中以 e.clipboardData.setData('text/plain', CONFIG.command) 覆盖剪贴板内容，构成命令注入式剪贴板劫持。
- HTML 标题为 Security Verification，并借助 hxxps://www[.]google[.]com/s2/favicons 动态加载品牌图标、初始化 i18n 多语言。
<!-- CLAUDE_AUDIT_END -->
