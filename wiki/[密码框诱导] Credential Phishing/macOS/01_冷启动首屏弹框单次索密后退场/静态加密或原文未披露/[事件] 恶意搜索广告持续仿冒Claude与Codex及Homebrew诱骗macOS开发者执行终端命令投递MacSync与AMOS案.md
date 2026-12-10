# [事件] 恶意搜索广告持续仿冒Claude与Codex及Homebrew诱骗macOS开发者执行终端命令投递MacSync与AMOS案

* **攻击类型**：高危权限诱导 · 恶意搜索广告（Malvertising）与合法 AI 共享对话滥用结合 ClickFix 终端命令诱骗及恶意 DMG 投递
* **活跃时间与地区**：2026 年 4 月 8 日至 6 月 14 日（Trend Micro 追踪 6 波攻势，覆盖 106 个独立恶意主机名、超 2,000 名受害者，4 月 10 日达单日峰值 192 次命中，第 5–6 波转向 `claude.ai` 共享对话并观测到超 106 个独立共享 ID）及 2026 年 11 月（Cato Networks 于 11 月 19 日披露新一轮仿冒活动，Moonlock 于 11 月 27 日汇总报道全年数百个 ClickFix 站点） · 全球与亚太地区（亚太受害者占比达 67.2%–67.4%，中国台湾以 772 次命中占总流量 30.5%，其后为日本 201 次、新加坡 188 次；第 5 波扩展至新加坡、台湾、印度、意大利与法国）
* **涉事软件与样本**：
  * **仿冒目标**：`Claude`（含 `Claude Code`、`Claude Desktop`、`Claude Desktop LM`）、`ChatGPT Codex`、`Homebrew`、`Perplexity`、`Cursor IDE`、`JetBrains`，并行投放伪装 Mac 磁盘清理/系统维护工具诱饵（如 `mac-clean-storage`、`fixmymac`、`mac-support`）及假冒 `Apple Support` / `Corda Team` 支持指引。
  * **滥用渠道与基础设施**：Google Ads（含活动 ID `23736589328`、第 6 波新增 33 个广告 ID 及 11 月被疑劫持的美国医疗企业广告账号）；92 个 GitLab Pages 子域（如 `claude-code-app.gitlab[.]io`、`claude-desktop-lm.gitlab[.]io`、`codexgpt.gitlab[.]io`、`perplexity-platform.gitlab[.]io`）；合法共享页 `claude[.]ai/share/<uuid>`（高频共享 ID `498818d9-1ddc-4fbb-9fa7-56dfb84840b0`，Anthropic 接报后已封禁涉事账号并下线页面）；仿冒站点 `claude-tools[.]com` 及关联载荷域名 `kmtxyn[.]com/agent`、`loserrq0j1sha8[.]com`。
  * **投递恶意家族**：`MacSync`（演化自 2025 年 `Mac.c`，暗网月租约 1,500 美元）与 `AMOS`（Atomic macOS Stealer，暗网售价约 3,000 美元）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：竞价广告引流与可信基础设施轮换

* **行为序列与强迫交互**：
  1. **GitLab Pages 轮换波次（2026 年 4–5 月，第 1–4 波）**：攻击者购买 Google Ads 针对搜索 AI 开发工具（占总流量 82.8%）与 Mac 系统清理工具的用户精准引流，高频轮换 92 个 `*.gitlab[.]io` 子域名规避黑名单封堵。
  2. **合法 AI 平台寄生波次（2026 年 5–6 月，第 5–6 波）**：攻击者直接滥用 `claude[.]ai` 的公开共享对话功能，使搜索广告落脚在持有效证书的官方域名下，令域名拼写检测、信誉过滤与浏览器安全告警全面失效。
  3. **账号劫持延续波次（2026 年 11 月）**：Cato Networks 发现攻击者疑利用遭劫持的美国医疗公司 Google Ads 账号推广假冒 Codex、Claude 与 Homebrew 站点，并在落脚页对访客设备指纹与系统版本分流，按平台投递对应载荷或跳转无关站点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体搜索广告正文。

#### 阶段 2：伪造官方安装与支持页面实施 ClickFix 或恶意 DMG 诱导

* **行为序列与强迫交互**：
  1. **ClickFix 终端指令路径**：仿冒站及伪造的 `claude.ai` 共享对话页面利用 macOS 开发者习惯从 Homebrew 等官网复制终端命令安装的肌肉记忆，冒充官方技术支持提供附带免责声明的分步指引，诱导访客打开 Terminal 粘贴运行经过编码的单行命令。
  2. **恶意 DMG 双轨投递路径**：部分站点（如 `claude-tools[.]com`）同时提供伪造 DMG 安装包下载，并配合 ClickFix 指引或盗用/劫持的有效 Apple 开发者 ID 签名以绕过 macOS Gatekeeper 检查。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 `claude.ai` 共享对话页面伪装身份与标题】**
> * 伪装分享方：`"Apple Support"`（苹果支持） / `"Corda Team"`（Corda 团队）
> * 诱饵页面标题：`"Running Claude Code on Mac"`（在 Mac 上运行 Claude Code）
> * 诱饵页面标题：`"Clearing disk space on macOS"`（在 macOS 上清理磁盘空间）
>
> **【原文转述话术】**
> * 仿冒支持对话与着陆页以完成 AI 开发工具部署、环境初始化或释放 macOS 磁盘空间为由，配以内联免责声明与分步操作说明，诱导用户打开 Terminal 并手动复制粘贴页面展示的安装指令。

#### 阶段 3：手动执行绕过 Gatekeeper 与多阶段载荷加载

* **行为序列与强迫交互**：
  1. 开发者将伪造安装指令粘贴至 Terminal 回车执行后，全程跳过下载隔离属性（quarantine）与 Gatekeeper 签名公证审查，直接拉取并解码运行多阶段 shell 加载脚本。
  2. 载荷脚本先校验系统是否启用俄语键盘布局或输入法以决定是否中止（独联体地区规避）；未命中排除条件时随即拉取并执行 `MacSync` 窃密器。DMG 支线则在安装后连接远端节点获取 macOS 可执行体，于用户 `Application Support` 目录构造仿冒 `Finder.app` 实现隐蔽驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：伪造系统密码框骗取口令并批量窃取高敏资产

* **行为序列与强迫交互**：
  1. 植入成功的 `MacSync` 或 `AMOS` 窃密木马弹出伪造的系统密码请求弹窗，诱骗开发者输入 macOS 开机密码。
  2. 获取凭据后，木马批量搜刮浏览器密码与 Cookie、密码管理器、SSH 密钥、本地文档、备忘录、剪贴板及加密货币钱包数据库（并可能替换合法加密钱包应用以套取助记词/口令），同时部署持久化后门并将窃得数据回传至远端 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段伪造密码框的逐字文案。

---

### 真实样本静态逆向与代码对抗特征

* **核心攻击阶段抽象**：本案融合**初始访问**（竞价搜索广告与可信平台共享页寄生）、**防御规避**（ClickFix 用户手动触发绕过 Gatekeeper、多层 Base64 编码脚本加载、键盘布局地区规避及盗用开发者签名）与**凭据获取/持久化**（伪造系统密码弹窗与仿冒 `Finder.app` 驻留）。
* **技术对抗与演进特征**：相比早期独立钓鱼域名，2026 年攻势显著升级为依托 `*.gitlab.io` 与 `claude.ai/share/` 等高信誉域承载 ClickFix 诱导，使传统基于 URL 信誉的防线失效；命令行加载链通过多阶段编码隐藏远端脚本地址并内建键盘布局检测逻辑，配合 DMG 双轨分发扩大对开发者群体的命中率。
* **端侧与平台协同缓解**：端侧应重点监控浏览搜索广告或公开共享页后紧随其后的终端剪贴板粘贴与编码拉取执行行为，引导开发者直接访问官方源并使用官方包管理器；平台与广告侧需强化对指向静态托管子域及 AI 共享对话链接的付费推广审核与滥用拦截（Anthropic 接报后已封禁涉事账号、关停恶意共享对话并强化滥用防护）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malicious Ads for Claude, Homebrew, and Codex Spreading MacSync & AMOS across Hundreds of Sites - Moonlock](https://moonlock.com/malicious-ads-claude-codex-homebrew)
  * [Threat Actors Abuse Google Ads & claude.ai Shared Chat for AI Developer Tool Malvertising - Trend Micro](https://www.trendmicro.com/en_us/research/26/f/claudeai-shared-chat-abused-in-malvertising.html)
