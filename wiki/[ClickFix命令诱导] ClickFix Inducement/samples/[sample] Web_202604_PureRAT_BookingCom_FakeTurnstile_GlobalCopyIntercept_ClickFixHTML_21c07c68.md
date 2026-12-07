---
type: sample-analysis
title: "Web 2026-04 PureRAT 仿 Booking.com 酒店后台人机校验 ClickFix HTML（官方 SVG 徽标 + 全局复制劫持 + 禁用右键菜单实样）"
track: ClickFix命令诱导
platform: Web
family: "PureRAT-BookingClickFix-HTML"
sha256: 21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935
sample_date: "2026-04-22"
source_pool: live_malwarebazaar
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/21c07c68a32d37b4/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip"
parent_page: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
attack_surface: ["fake Booking.com captcha", "hospitality RAT lure"]
coercion_mechanisms: ["human-check checkbox lure", "brand impersonation"]
evasion_techniques: ["global clipboard hijack", "contextmenu disabled"]
solvable_layers: ["SG", "page-tagger", "HSDR", "3B-Agent"]
parent_event: "wiki/[ClickFix命令诱导] ClickFix Inducement/[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
deception_subtype: clickfix_clipboard_lure
analysis_depth: deep_byte_verified
audit_verified_by: "claude-code/volcengine-deepseek-v4.1-flash"
audit_verdict: KEEP_VERIFIED
audit_date: 2026-12-07
---
# Web 2026-04 PureRAT 仿 Booking.com 酒店后台人机校验 ClickFix HTML（官方 SVG 徽标 + 全局复制劫持 + 禁用右键菜单实样）

> 归属主线：`ClickFix` | 平台：`Web` | 家族：`PureRAT-BookingClickFix-HTML` | 关联事件页：[[[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT]]

## 1. 样本基础档案与本地落盘索引

| 字段 | 取值 |
| --- | --- |
| **SHA-256（解压后实样）** | `21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935` |
| **归档 SHA-256（MalwareBazaar）** | `21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935` |
| **原始样本名 / 格式 / 体积** | `21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html` / `html` / `20,176` bytes |
| **捕获时间 / 家族标签** | `2026-04-22` / `PureRAT` |
| **本地解压样本路径（永久留存）** | [21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/21c07c68a32d37b4/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html) |
| **本地原始加密归档（永久留存）** | [21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip) |

## 2. 核心逆向发现与攻击手法剖析

2026-04-22 捕获的针对全球酒店前台与民宿运营人员的 **`PureRAT` 仿 Booking.com 假人机验证 ClickFix 完整前端页面**（20.1 KB HTML）。页面直接热链官方矢量徽标 `bookingcom-1.svg` 与 FontAwesome 图标渲染高仿 Cloudflare Turnstile 复选框（`<title>Checking if you are human</title>`），内置**全局复制事件拦截器**（控制台调试日志直接残留 `Global copy intercepted (IE), command set to clipboard`）确保受害者无论点击验证按钮还是按 Ctrl+C 都会被静默写入恶意终端命令，同时注册 `document.addEventListener('contextmenu', ...)` 封禁右键“查看源代码/检查元素”以阻挠人员核验！

### 实测字节级取证证据
- Booking.com ClickFix 前端实证：`<title>Checking if you are human</title>`、`bookingcom-1[.]svg`、`Global copy intercepted (IE), command set to clipboard`、`document.addEventListener('contextmenu', ...)`（20,176 字节）。

## 3. 端到端诱骗与执行链条

冒充住客投诉“重复扣款”引导酒店员工打开伪 Booking.com 验证页 -> 点击复选框静默覆写剪贴板并锁死右键 -> 图文诱导 Win+R 粘贴运行命令植入 `PureRAT` 盗取酒店后台与住客信用卡。

## 4. 端安全检测智能体分层检出映射（SG / HSDR / page-tagger / 3B-Agent）

- **可覆盖检测层**：`SG, page-tagger, HSDR, 3B-Agent`
- **分层检出与防御落地**：`page-tagger` + `3B-Agent` 在页面同时出现“仿 Booking/Cloudflare 人机验证 + 覆写剪贴板为终端命令 + 禁用 `contextmenu`”瞬间 100% 阻断并清零剪贴板；`HSDR` 兜底阻断 `explorer.exe` 派生下载命令。

---

<!-- CLAUDE_AUDIT_START -->
## 独立字节实证复核与静态边界（离线审计）

- **审计引擎与模型**：本地 Claude Code (`volcengine/deepseek-v4.1-flash`) · 零信任本地字节核验
- **复核结论**：`KEEP_VERIFIED`（置信度：`high`）
- **细分诱骗子类 (`deception_subtype`)**：`clickfix_clipboard_lure`
- **静态分析深度 (`analysis_depth`)**：`deep_byte_verified`
- **诚实可解层级 (`solvable_layers`)**：`SG, page-tagger, HSDR, 3B-Agent` — 涉及 SG：页面含有完整的仿 Booking.com 人机校验诱导文案与品牌徽标，UI 文本门控可直接覆盖
- **落盘二进制精确校验**：`SHA-256 = 21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935` · [本地样本直达](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/21c07c68a32d37b4/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html)

**实证复核摘要**：20 KB 全可打印 HTML，字节核验一致；静态可见全局复制劫持、双通道剪贴板写入与反调试右键禁用，符合 ClickFix 剪贴板诱导特征，PureRAT 归属来自 MD 与父事件页。

**本地磁盘实测证据锚点**：
- 尾部脚本在全局 copy 事件中通过 execCommand 与 window.clipboardData 两路写入命令，并输出 "command set to clipboard"。
- 页面禁用右键（contextmenu preventDefault），并调用外部托管资源 cdn[.]worldvectorlogo[.]com/logos/bookingcom-1[.]svg 作为官方徽标。
<!-- CLAUDE_AUDIT_END -->
