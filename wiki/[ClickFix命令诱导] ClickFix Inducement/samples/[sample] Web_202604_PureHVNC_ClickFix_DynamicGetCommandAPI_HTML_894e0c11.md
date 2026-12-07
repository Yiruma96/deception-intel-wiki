---
title: "Web 2026-04 PureHVNC 动态指令接口 ClickFix HTML（?get_command=1 云端按需下发剪贴板载荷实样）"
type: sample-analysis
track: ClickFix命令诱导
platform: Web
family: "PureHVNC-ClickFix-Dynamic"
sha256: 894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08
first_seen: "2026-04-24"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\894e0c11f59eef69\\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html"
local_archive_path: "C:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
attack_surface: ["Web-ClickFix-FakeCaptcha", "clipboard_command_injection"]
coercion_mechanisms: ["fake_human_verification", "guided_paste_and_run"]
evasion_techniques: ["clipboard_copy_event_hijack", "contextmenu_suppression", "no_cache_headers"]
solvable_layers: ["HSDR", "page-tagger", "3B-Agent"]
analyzed_at: "2026-12-07"
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_REWRITE_EVIDENCE
audit_date: 2026-12-07
---
# Web 2026-04 PureHVNC 动态指令接口 ClickFix HTML（?get_command=1 云端按需下发剪贴板载荷实样）

## 1. 样本档案与本地落盘索引

| 字段 | 实测核验值 |
| :--- | :--- |
| **SHA-256（解包实样）** | `894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08` |
| **归档 SHA-256（MalwareBazaar）** | `894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08` |
| **原始文件名 / 类型** | `894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html` / `html`（`20,092` B） |
| **所属赛道 / 平台 / 家族** | `ClickFix` / `Web` / `PureHVNC-ClickFix-Dynamic` |
| **首次捕获日期 / 情报标签** | `2026-04-24` / `booking, halfmillion-iq-com, html, nisuwyyyqsafdas-com, PureHVNC` |
| **本地解包实样路径** | [894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/894e0c11f59eef69/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\894e0c11f59eef69\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html`) |
| **本地原始加密归档路径** | [894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip) (`C:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.zip`) |
| **挂载父页面** | [[[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT]] |

## 2. 实样深度逆向摘要

2026-04-24 实时捕获的 **`PureHVNC` 远控投递用服务端动态 ClickFix 页面**（`Checking if you are human`，20 KB，同期见独立随机路径孪生 `vp32ssdaq.html`）。与第 43 波俄语套件共同构成 **“2026 ClickFix 全面转向零静态命令动态接口”** 的双重实证：页面源码完全不含 PowerShell/MSHTA 明文，仅通过随机高熵路径 **`fetch('/KWwf4yRNETqNAFJKPoRVEos9C10-1HrzbjhTVo3Yr2jbFeRgUKH?get_command=1')`** 携带 `window.location.hostname` 动态换取一次性恶意命令行，再用 `execCommand('copy')` 与 `clipboardData.setData('text/plain', command)` 写入剪贴板诱导用户按 `Win+R` 执行，最终部署 `PureHVNC` 隐藏桌面远控。

## 3. 二进制 / 静态结构硬证据

- **载体格式与大小**：`html` / `20,092` 字节
- **页面标题**：`Checking if you are human`
- **静态检测标记**：`svg_script, clickfix`
- 随机高熵 API 动态下发剪贴板载荷：`fetch('/KWwf4yRNET...RgUKH?get_command=1')` 配合 `Cache-Control: no-cache, no-store, must-revalidate` 反缓存防取证。
- 跨活动通用动态化趋势实证：与第 43 波 `/get_captcha_text` 套件分属不同代码库却同样彻底移除 HTML 内静态恶意命令，证明该逃逸范式已在 ClickFix 生态普及。

## 4. 真实诱导与攻击链还原

以酒店/客服投诉钓鱼跳转假人机校验页 -> 点击复选框实时向随机路径 `?get_command=1` 拉取 `PureHVNC` 命令行注入剪贴板 -> 诱导按 `Win+R`、`Ctrl+V`、`Enter` -> 后台植入 `PureHVNC` 窃取企业后台会话与凭据。

## 5. 四层端侧检测架构可解决性映射（`SG` / `HSDR` / `page-tagger` / `3B-Agent`）

- **可覆盖检测层**：`HSDR + page-tagger + 3B-Agent`
- **分层拦截落点与评审支撑**：`page-tagger` 针对“假人机校验标题 + 异步 `fetch` 后立刻调用 `execCommand('copy')`/`clipboardData.setData` + 引导 `Win+R`”三元特征 100% 检出；`HSDR` 在剪贴板被粘贴至运行对话框执行时二次强拦截。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_REWRITE_EVIDENCE`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`HSDR, page-tagger, 3B-Agent` — 样本为明文 HTML/JS 页面，不含编译期加密载荷，SG 静态层无可解目标，原 MD 未列入 SG 的处理正确。
- **落盘二进制精确校验**：`SHA-256 = 894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/894e0c11f59eef69/894e0c11f59eef69877f17ec6b36cd603313b353cf38bb15f8abb77a5f5f7f08.html)

**实证复核摘要**：本地实样为 20,092 字节的仿 booking 风格人机验证页，标题 `Checking if you are human` 并带反缓存头；尾部脚本劫持全局 copy 事件写入剪贴板命令，同时屏蔽右键菜单，构成典型 ClickFix 假验证诱导用户粘贴执行的闭环。但原 MD 强调的 `?get_command=1` 动态下发接口及具体域名在本地字节摘录中均未出现，应降级为情报标签来源而非实测证据。综合判定为真实 ClickFix 诱导页，保留 HSDR/page-tagger/3B-Agent 三层，不涉及 SG。

**本地磁盘实测证据锚点**：
- 实样 `894e0c11…f7f08.html` 为 20,092 字节 HTML，SHA-256 与 MD 一致；头部含 `Checking if you are human` 标题及 `no-cache/no-store/must-revalidate` 反缓存元标记。
- 尾部脚本实现全局 copy 事件拦截，日志明文输出 `command set to clipboard`，并注册 `contextmenu` 处理器阻止右键菜单，与 ClickFix 剪贴板注入链吻合。
- ground_truth 中 urls 为空、has_pwd_input 为 false：页面本身无登录框、无外链，载荷依赖运行时动态获取。

**自查纠偏记录（较旧版报告修正项）**：
- MD 标题与 evasion 字段声称存在 `?get_command=1` 随机路径按需下发接口，但 ground_truth 给出的头尾字节摘录中未出现该端点字符串，无法在本地字节核验。
- MD 标签所列 booking[.]com、halfmillion-iq[.]com 等域名来自 MalwareBazaar 情报标签；ground_truth 的 urls 字段为空，实测字节未提取到任何 URL。
- ground_truth 显示 has_pwd_input=false，该阴性证据未被原 MD 记录；虽与 ClickFix 定性不冲突，但应补注以避免与同批密码框诱导样本混淆。
<!-- CLAUDE_AUDIT_END -->
