---
type: sample-analysis
title: "Web 2026-04 PureRAT 仿 Booking.com 酒店后台人机校验 ClickFix HTML（官方 SVG 徽标 + 全局复制劫持 + 禁用右键菜单实样）"
track: "ClickFix"
platform: "Web"
family: "PureRAT-BookingClickFix-HTML"
sha256: "21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935"
sample_date: "2026-04-22"
source_pool: "live_malwarebazaar"
sample_on_disk: true
local_sample_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/21c07c68a32d37b4/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.html"
local_archive_path: "C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/raw/21c07c68a32d37b4dfcdcf4d321e26105f7f41a079d7a6e9c66867737409a935.zip"
parent_page: "[事件] Booking.com I Paid Twice酒店后台住客投诉跳转ClickFix植入PureRAT.md"
attack_surface: ["Web-ClickFix-FakeTurnstile-HTML", "Hospitality-Targeted-RAT"]
coercion_mechanisms: ["booking-com-checking-if-you-are-human-turnstile-lure"]
evasion_techniques: ["global-clipboard-copy-event-hijack", "contextmenu-disable-anti-inspect", "official-bookingcom-cdn-svg-logo-hotlink"]
solvable_layers: ["SG", "page-tagger", "HSDR", "3B-Agent"]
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
