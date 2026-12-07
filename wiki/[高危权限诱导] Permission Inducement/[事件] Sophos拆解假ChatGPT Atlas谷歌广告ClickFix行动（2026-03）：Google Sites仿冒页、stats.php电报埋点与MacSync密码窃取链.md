# Sophos拆解假ChatGPT Atlas谷歌广告ClickFix行动（2026-03）：Google Sites仿冒页、stats.php电报埋点与MacSync密码窃取链

- **追踪批次**：`Hop-196B`（macOS 高危权限诱导专项）
- **涉及地区**：全球
- **披露/更新时间**：2026-03-11
- **§0 准入自检**：具备完整App/界面诱骗环节（攻击者投放Google赞助广告冒充“chatgpt atlas”并托管于sites.google.com，点击“Download for macOS”后弹出ClickFix分步终端指令页与“For experienced users”假GitHub诱导框，借Bash脚本弹出密码框窃取登录密码并运行MacSync窃密器），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Sophos于2026年3月拆解了一起高度工业化的macOS ClickFix窃密活动。受害者在Google搜索“chatgpt atlas”等热门AI工具关键词时，排在首位的赞助广告将其导向托管在合法`sites.google.com`上的高仿OpenAI/ChatGPT网站；点击右上角“Download for macOS”后并不下载DMG，而是弹出经典的ClickFix分步指令框（另见“For experienced users”高仿GitHub安装模板并刻意嵌入Apple官方域名增强可信度）。页面内置JavaScript向`/app/stats.php`静默上报访客及“已复制终端命令”计数至攻击者Telegram机器人实现实时转化率监控。一旦用户在Terminal执行混淆命令，拉取的Bash脚本随即索取macOS登录密码并运行`MacSync`信息窃取木马，直接绕过Gatekeeper与XProtect。

## 2. 端侧四阶段交互链

1. **Google赞助广告与`sites.google.com`高仿OpenAI落地页**：用户搜索“chatgpt atlas”点击置顶广告，进入托管在Google官方云站点域名下的逼真ChatGPT下载页。
2. **“Download for macOS”触发ClickFix与实时电报埋点**：点击下载后弹出分步终端命令框（或“面向高级用户”假GitHub安装页），用户点击复制时JS静默向`/app/stats.php`回传Telegram统计告警。
3. **终端自执行绕过Gatekeeper与XProtect**：受害者将混淆命令粘贴进macOS Terminal回车执行，直接从攻击者服务器拉取并运行恶意Bash脚本，完全绕过浏览器下载隔离与Gatekeeper。
4. **诱导输入系统密码并投递`MacSync`窃密器**：Bash脚本弹出密码提示窃取用户登录密码，随后拉取执行`MacSync` Mach-O窃密载荷收割钥匙串、浏览器与加密钱包。

## 3. 核心要点提炼

- 善用“Google赞助广告 + `sites.google.com`可信域名 + ‘面向资深用户’心理奉承话术”三重信任杠杆，显著抬高Mac用户执行终端命令的转化率。
- 首次通过`/app/stats.php`向Telegram实时上报命令复制转化率，揭示ClickFix黑产已具备互联网增长运营级A/B测试能力。
- 结合macOS `26.4+`原生Terminal粘贴告警与端侧阻止非信任脚本请求密码是切断该链条的双核心防线。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：封禁恶意`sites.google.com`仿冒子路径与关联`MacSync`分发域，在macOS端开启Terminal恶意粘贴拦截及未公证Mach-O执行阻断。
- **HSDR（端侧行为检测）**：建立“浏览器访问`sites.google.com`等托管页并复制含`base64`/`curl`命令 -> Terminal执行Bash脚本 -> 弹窗索取系统密码并落地Mach-O”的高危关联规则。
- **page-tagger（界面语义识别）**：识别仿冒ChatGPT/GitHub下载页中出现“Download for macOS”却未触发文件下载、反而要求复制终端命令的ClickFix高危欺诈UI。
- **3B Agent（端侧智能决策）**：在用户将浏览器复制的混淆命令粘贴到Terminal瞬间强力拦截，并提示“正规Mac软件下载页绝不会要求在终端粘贴执行未知脚本”。

## 5. 一手验证来源

- [Evil evolution: ClickFix and macOS infostealers - Sophos](https://www.sophos.com/en-us/blog/evil-evolution-clickfix-and-macos-infostealers)
