# [事件] Recorded Future 半年报揭示 AMOS 借 Cursor AI 智能体会话投递及 MacSync 寄生 Medium 与短视频教程免自建站分发新态势案

* **攻击类型**：高危权限与执行诱导 / 寄生合法 AI 编程工具、可信内容平台与 ClickFix / InstallFix 终端命令诱导窃密
* **活跃时间与地区**：2024 年基础设施演进至 2026 年上半年集中爆发 · 全球（2024 年监测覆盖约 200 个国家/地区，2026 H1 重点波及全球 macOS 与跨平台开发者及普通终端用户） · 关键定量指标：2024 年全球已验证唯一 C2 服务器数量同比翻倍、管理面板增长 69%；2026 H1 监测到 215 个活跃利用 CVE（同比增 34%），在关联后渗透恶意载荷的漏洞中窃密器（Stealware）居首（29 起），并在 Insikt Group 恶意软件报告中紧随 RAT 位列第二；2026 Q2 开源生态单季检出超 46.4 万个恶意包（96.6% 位于 npm）
* **涉事软件与样本**：核心窃密家族包括 Atomic macOS Stealer（AMOS）、MacSync、Vidar、Amatera、GlassWorm，以及同期借同类 AI 工具链投递的 REMCOS RAT、PlugX 与 Shai-Hulud（2024 年基线以 LummaC2 等 MaaS 窃密器为主导）；被寄生与仿冒的合法平台及开发者环境包括 **Cursor AI 智能体会话**、**OpenClaw 本地智能体技能生态**、**`claude.ai`**、**`Medium`**、**GitHub**（伪装泄露版 Claude Code 仓库）、**Google 赞助搜索广告**、**TikTok / Instagram Reels**、克隆版 Claude Code 安装页及 Open VSX / npm 生态（原始趋势报告未披露具体样本哈希与 C2 域名）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：放弃自建站，全面寄生合法 AI 生态与主流 UGC 平台

* **行为序列与强迫交互**：
  1. **基础设施免自建站转型**：延续 2024 年起滥用 Cloudflare 等 CDN 与 Discord、Telegram、Ngrok 等合法互联网服务（LIS）的趋势，2026 年上半年窃密团伙进一步转向直接依托高信誉第三方平台与常规开发工作流实施投递，以“正常化伪装（evasion through normalcy）”规避传统域名封禁与网络层信誉拦截。
  2. **多线高可信诱饵矩阵部署**：
     * **AMOS 线**：攻击者制作伪装为实用本地 AI 自动化扩展的恶意 OpenClaw 技能包，并直接将载荷投递嵌入 **Cursor AI 智能体会话（Cursor AI agent sessions）** 上下文中。
     * **MacSync 线**：攻击者购买 Google 赞助搜索广告，将寻找工具或教程的用户导向直接托管在 **`claude.ai`** 与 **`Medium`** 合法域名下的 ClickFix 风格诱导页面。
     * **同期关联窃密线（Vidar / Amatera / GlassWorm）**：Vidar 利用伪装成“泄露版 Claude Code”的木马化 GitHub 仓库、受损 WordPress 站点，以及发布在 **TikTok 与 Instagram Reels** 上的短视频教程引流；Amatera 搭建克隆版 Claude Code 安装页与虚假验证码页面；GlassWorm 则在 Open VSX 扩展市场投放木马化扩展包。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · 寄生平台与社工诱饵主题】**
> * **TikTok / Instagram Reels 短视频教程（Vidar）**：向观众承诺提供「免费高级付费软件（free premium software）」的快捷获取或激活教程。
> * **恶意 OpenClaw 技能与伪造仓库（AMOS / Vidar / Amatera）**：伪装成实用的本地 AI 智能体自动化技能、所谓的「泄露版 Claude Code（leaked Claude Code）」源码仓库，或仿冒 Claude Code 官方安装引导页。
> * **合法平台 ClickFix / 虚假验证页（MacSync / Amatera）**：依托 `claude.ai`、`Medium` 等可信页面呈现 ClickFix / InstallFix 风格指引或虚假验证码验证提示。

#### 阶段 2：借搜索广告、算法推荐与 AI 编程流程诱导进入

* **行为序列与强迫交互**：
  1. 普通用户与开发者通过 Google 赞助搜索结果点击进入 `Medium` 或 `claude.ai` 页面、在 TikTok / Instagram Reels 刷到免费激活教程，或在 GitHub 与扩展市场搜索热门 AI 编程工具（如 Claude Code、OpenClaw）时落入伪装入口。
  2. 由于承载页面本身具备合法平台顶级域名与有效 HTTPS 证书，传统基于域名黑名单与浏览器信誉评分的拦截机制难以在访问阶段触发告警。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内 AI 会话越权执行与 ClickFix / InstallFix 拆盾

* **行为序列与强迫交互**：
  1. **AI 智能体会话与技能直接投递（AMOS）**：开发者在 Cursor AI 智能体会话中执行受污染的会话流程，或在本地 AI 智能体环境中安装运行恶意 OpenClaw 技能包，借开发工具自带的高权限执行路径直接触发 AMOS 落地。
  2. **终端指令复制与安装引导拆盾（MacSync / Amatera / Vidar）**：受害者按照 `Medium`、`claude.ai`、克隆安装页或短视频教程中的 ClickFix / InstallFix 指引，手动执行脚本或安装命令（部分虚假验证码链路亦借助微软签名系统脚本代理执行），由用户亲手绕过操作系统默认的未签名下载拦截防线。
  3. **AI 编程工具配置持久化延伸（Shai-Hulud）**：同期供应链攻击（如 Shai-Hulud）进一步针对 Claude Code 配置文件植入启动会话钩子（Session Hooks），使受信任的 AI 开发工具每次启动时自动重新执行恶意载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体逐字命令行文案。

#### 阶段 4：跨端凭据洗劫、开发者密钥收割与账号横向接管

* **行为序列与强迫交互**：
  1. AMOS、MacSync、Vidar 与 Amatera 等窃密器在终端落地后，集中窃取浏览器保存的账号密码、会话凭据、加密货币钱包数据以及本地开发者凭证库。
  2. 面向开发者工作站的窃密行动（如 GlassWorm 及同期 TeamPCP 供应链入侵）进一步提取 GitHub 令牌、云平台凭据、SSH 密钥、CI/CD 机密及扩展存储凭据，随即转向接管开发者账号并向下游代码仓库与软件包生态横向扩散。
  3. 整体来看，2026 年上半年涉 AI 恶意活动仍主要处于 Recorded Future AI 恶意软件成熟度模型（AIM3）的 1–3 级（实验、采纳与优化阶段），核心风险在于攻击者借助 AI 工具生态与可信平台加速投递、提升社工可信度并隐匿于日常开发与使用流程之中；整体战术高度集中于**用户社工执行与脚本执行（Initial Access / Execution）**、**可信平台防御规避（Defense Evasion）**及**多源凭据窃取（Credential Access）**。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [H1 2026 Malware Trends: AMOS Delivery via Cursor AI Agent Sessions & MacSync Hosted on Medium and Legitimate Platforms - Recorded Future](https://www.recordedfuture.com/research/h1-2026-malware-vulnerability-trends)
  * [Malicious Infrastructure Insights: MaaS Stealer Ecosystem Dominance Across Endpoints - Recorded Future](https://www.recordedfuture.com/research/2024-malicious-infrastructure-report)
