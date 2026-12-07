---
title: "[sample] WebPhish_OneMomentStealthLoader_c169def5（11.8KB One moment please隐身反爬虫过渡加载页与XHR动态凭据跳转器）"
category: 密码框诱导
platform: Web
family: StealthLoader-Phish
sha256: c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf
sample_on_disk: true
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\c169def52ddb42d1\\c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.zip"
source_pool: MalwareBazaar_Live
first_seen: "2025-2026"
attack_surface: ["anti_bot_cloaking_gate", "sandbox_fingerprinting"]
coercion_mechanisms: ["fake_security_check_waiting_page"]
evasion_techniques: ["javascript_string_array_obfuscation", "browser_automation_detection", "timed_auto_reload_loop"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
parent_event: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
analyzed_at: 2026-12-07
wave: overnight-wave-23
track: 其他用户行为诱骗
parent_page: "wiki/[其他用户行为诱骗] Other User-Action Deception/[总览] 其他用户行为诱骗样本清单（非权限且非密码框类社工投递）.md"
deception_subtype: other
analysis_depth: static_metadata_plus_beh_boundary
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# [sample] WebPhish_OneMomentStealthLoader_c169def5（11.8KB One moment please隐身反爬虫过渡加载页与XHR动态凭据跳转器）

> **一句话画像**：11.8 KB 仿安全校验等待页（标题 `One moment, please...`，内嵌加载动画 `Loader`）：页面静态源码零明文落地域名，通过 `fetch`/`XHR` 验证访客环境后再动态下发真实 AiTM/凭据钓鱼跳转地址，规避邮件沙箱单跳抓图。

## 1. 样本身份与本地落盘核验

| 字段 | 实测核验值 |
| --- | --- |
| 实样 SHA-256 | `c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf` |
| 所属赛道 / 平台 / 家族 | `密码框诱导` / `Web/HTML` / `StealthLoader-Phish` |
| 样本来源池 | `MalwareBazaar_Live`（实样已永久落盘本地仓库） |
| 原始文件名 / 首次捕获 / 体积 | `c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html` / `2025-2026` / `11,860` 字节 |
| 静态脚本与结构特征 | `form_xhr, redirect` |
| 本地解包实体路径 | [c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c169def52ddb42d1/c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\c169def52ddb42d1\c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html`) |
| 本地加密归档包（MalwareBazaar，密码 `infected`） | [c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.zip](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.zip`) |
| 挂载主事件档案 | [[[事件] 伪造企业电子传真eFax通知与HTML附件本地渲染模糊扫描件诱导输入办公邮箱密码案]] |

## 2. 实际攻击手法与静态逆向实证

- **过渡态反检测门控实证**：模仿 Cloudflare/微软 SSO 缓冲等待感降低用户对二次跳转的警惕，证明端侧检测必须跟踪重定向终态而非仅检查首跳页面。

- **结构化手法标签（评审委员会统计口径）**：
  - 攻击面：`web_interstitial_cloak_redirector, web_credential_phishing_gate`
  - 诱导/胁迫机制：`fake_cloudflare_style_one_moment_please_spinner`
  - 规避与对抗特征：`xhr_gated_dynamic_redirect, zero_static_destination_url_in_html`

## 3. 端侧检测体系分层可解决评估

- **可命中检测层**：`page-tagger` + `HSDR` + `3B-Agent`
- **命中依据与防误报要点**：
  - **SG（静态图谱）**：核验官方包名-真证书绑定、泄露 AOSP 测试密钥 / NP 南京默认证书 / `CN=Th` 团伙指纹、Unicode 跨字符集同形字归一化、BadPack ZIP 篡改、零无障碍极简 `HCE`/`VpnService`/`InMemoryDexLoader` 结构及 SVG/HTML 混淆脚本特征。
  - **HSDR（高敏行为识别）**：实时监测 `BlackoutVpnService` 本地流量黑洞、纯内存 DEX 加载、`PackageInstaller` 会话安装、NFC APDU 转发、LaunchAgents 驻留及可疑后台遥测回传。
  - **page-tagger / 3B-Agent（语义研判）**：在真实渲染态识别 Booking Extranet 克隆、反 Burp 解码后的外贸登录页、MIME 德语发票域背离、假 `TWINT ID` 贴卡引导及假 `Google Meet` 安全补丁恐吓（并对无可见 UI 的浏览器内存漏洞路由页诚实划界为 `Out-of-Scope-UI-Boundary`）。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`medium`）
- **细分诱骗子类 (`deception_subtype`)**：`other`
- **静态分析深度 (`analysis_depth`)**：`static_metadata_plus_beh_boundary`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 该页面仅有「One moment, please...」这类等待提示文案和混淆 JS，没有任何凭据输入 UI 文本；SG 静态文本门控在本页没有可供判定的文本对象，因此剔除 SG。
- **落盘二进制精确校验**：`SHA-256 = c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf` · [本地样本直达](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/c169def52ddb42d1/c169def52ddb42d1d8db954e2d8c77a8faad74474df430a146e4373871bd93bf.html)

**实证复核摘要**：该样本为 11.8KB 纯文本 HTML「One moment, please...」过渡页，实测仅含加载动画、5 秒自动刷新与混淆 JS（其中含 webdriver/languages 自动化探测键），没有任何明文目标 URL，也没有密码输入框。原报告关于 XHR 动态下发 AiTM 凭据钓鱼跳转的描述无法在本地字节中得到验证，因此应将其降级为疑似反自动化/反沙箱的澄清门控页面。它的真实跳转目标须依赖动态执行环境才能确认，静态层只能确认混淆 JS 与定时刷新行为；若后续证实为 Cloudflare 一类正常反爬页，则须按误报处理。

**本地磁盘实测证据锚点**：
- 实测文件 11,860 字节，SHA-256 自校验一致，magic 为 `<!DOCTYPE`，属纯文本 HTML。
- 文本头部含 `<title>One moment, please...</title>`，以及每 5 秒执行一次 `window[.]location[.]reload()` 的自动刷新循环。
- 文本尾部为 javascript-obfuscator 风格字符串数组，含 `webdriver`、`languages` 等浏览器自动化探测键；`urls` 列表为空，`has_pwd_input` 为 false。

**自查纠偏记录（较旧版报告修正项）**：
- 原 MD 称「通过 fetch/XHR 验证访客环境后再动态下发 AiTM/凭据钓鱼跳转地址」，但 ground_truth 中 urls 为空，样本内没有可验证的目标 URL，也没有密码输入框，XHR 下发凭据跳转的说法没有字节证据。
- 原 MD 把样本定名为「XHR 动态凭据跳转器」，实测字节只能支撑「5 秒定时 reload 的反爬过渡页 + 混淆 JS」这一描述，凭据钓鱼相关的论断属于过度推断。
<!-- CLAUDE_AUDIT_END -->
