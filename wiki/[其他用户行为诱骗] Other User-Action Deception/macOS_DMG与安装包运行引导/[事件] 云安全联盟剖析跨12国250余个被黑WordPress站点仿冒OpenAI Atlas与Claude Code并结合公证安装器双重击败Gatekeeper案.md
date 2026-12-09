# [事件] 云安全联盟剖析跨12国250余个被黑WordPress站点仿冒OpenAI Atlas与Claude Code并结合公证安装器双重击败Gatekeeper案

* **攻击类型**：高危权限诱导 / macOS ClickFix 终端粘贴诱骗与公证签名安装包投递窃密木马（Infostealer）
* **活跃时间与地区**：2025 年 11 月至 2026 年 2 月三大主要波次（2026 年 3 月 16 日 CSA 发布研报；家族最早于 2025 年 4 月以 Mac.c Stealer 出现） · 澳大利亚、巴西、加拿大、捷克、德国、印度、以色列、新加坡、斯洛伐克、瑞士、英国与美国共 12 国企业研发及运维终端 · 涉及 250 余个被攻陷合法 WordPress 站点；独立溯源的 Claude AI 制品诱饵被浏览超 15,600 次，另有 24 个伪造 GitHub 仓库仿冒超 40 款 macOS 应用；ClickFix 检测量在 2024–2025 年激增超 500%，MacSync 同期快速感染数百台设备。
* **涉事软件与样本**：恶意家族为 MacSync（原名 Mac.c Stealer，MaaS 模式运营，衍生变种含 SHub Stealer，后期亦与 DigitStealer、AMOS 协同投放）；仿冒对象包括 OpenAI Atlas / ChatGPT Atlas、ChatGPT、Anthropic Claude Code、OpenAI Sora 2、TradingView 及视频通话客户端；依托被黑 WordPress、被盗认证 Google Ads 账户、Meta 广告、`sites.google.com`、ChatGPT 分享页、Claude AI 制品页及伪造 GitHub Pages 分发；已吊销的苹果开发者团队标识为 `GNJLS3UYZ4`（关联 25.5 MB 膨胀公证 DMG 安装包），典型投递/C2 域名包括 `tradingview.promo2026[.]com`、`sorachatgpts[.]com`、`focusgroovy[.]com`、`gatemaden[.]space` 等。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被黑站点与可信平台广告引流（跨 12 国三波次投放）

* **行为序列与强迫交互**：
  1. **波次一（2025 年 11 月）**：利用 Google 赞助搜索结果拦截搜索「ChatGPT Atlas」的用户，先导流至托管在 `sites.google.com` 的仿冒着陆页借谷歌域名背书，再跳转至托管在被黑 WordPress 站点的恶意脚本下载链路。
  2. **波次二（2025 年 12 月）**：继续通过 Google Ads 将搜索流量导向合法的 ChatGPT 公开分享对话页面，借官方平台可信度二次跳转至高仿 GitHub 风格的恶意安装引导页。
  3. **波次三及关联分支（2026 年 1–2 月）**：在 250 余个被攻陷 WordPress 站点分发动态内存载荷；关联行动同时滥用被盗的加拿大儿童慈善机构与哥伦比亚手表零售商 Google Ads 认证账号推广官方 Anthropic 平台上的恶意 Claude AI 制品，并通过 Meta 广告与 24 个伪造 GitHub 仓库仿冒 Sora 2、TradingView 等 40 余款工具。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼制品与品牌诱饵名称（原文披露）】**
> * 恶意 Claude AI 制品标题：`"macOS Secure Command Execution"`（macOS 安全命令执行）
> * 搜索广告与着陆页核心仿冒主题：`"ChatGPT Atlas"`（ChatGPT Atlas 浏览器/工具）、OpenAI Atlas、Anthropic Claude Code、OpenAI Sora 2 及 TradingView 安装页。

#### 阶段 2：双轨绕过 macOS 原生 Gatekeeper 防线（ClickFix 终端粘贴 × 公证 DMG 安装器）

* **行为序列与强迫交互**：
  1. **路线 A（ClickFix 终端粘贴诱骗）**：页面伪装为官方安装文档、人机校验流程、软件报错修复提示或 AI 生成技术文档，迎合开发者对单行命令行安装（类 Homebrew / 云 CLI 习惯）的熟悉度，诱导用户复制命令并在系统 Terminal 中粘贴执行；由于 Gatekeeper 与公证仅校验软件包而不审查用户主动键入的终端命令，整个过程无需软件漏洞即可无预警绕过拦截（且不受 FIDO2 抗钓鱼多因素认证约束）。
  2. **路线 B（代码签名与公证 DMG 正面穿透）**：后期演进变种借假冒视频通话客户端分发经有效 Apple 开发者证书（`GNJLS3UYZ4`）签名并通过苹果官方公证（Notarized）的 DMG 安装包，在双击安装时完全不触发 Gatekeeper 安全告警。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意着陆页以合法安装指南、CAPTCHA 验证流程、软件故障修复步骤或 AI 生成技术文档的口吻，提示受害者打开 macOS 终端（Terminal），复制粘贴并运行所谓的官方安装命令以完成 AI 工具部署。

#### 阶段 3：隐蔽执行、环境探测与凭证校验

* **行为序列与强迫交互**：
  1. 终端指令或公证安装包内的辅助程序从远端拉取编码载荷直接执行；2026 年 2 月波次进一步升级为纯内存动态脚本执行，并在运行前主动检查主机是否加入企业域以及已安装的安全防护软件。
  2. SHub 变种通过本地目录服务校验已窃取的 macOS 登录密码是否有效，并以伪装的 Google 更新程序注册用户态 `LaunchAgent` 实现持久化，同时内置 3,600 秒执行频控以削弱沙箱取证特征。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：研发云底座核心凭据收割与事后自毁

* **行为序列与强迫交互**：
  1. 木马系统性搜集 Chromium / Firefox 浏览器密码与 Cookie、macOS Keychain 钥匙串（含数据库密码、内部证书私钥与 IDE 凭证）、SSH 私钥（`~/.ssh`）、AWS 凭证（`~/.aws`）、Kubernetes 集群配置（`~/.kube`）、超 40 款加密货币钱包及超 20 款密码管理器金库，以及 PDF/DOCX/表格文档、Apple Notes、Telegram 与企业 RDP 连接文件。
  2. 窃取数据被打包为加密/压缩归档（如 `osalogging.zip` 或 `shub_log.zip`）外传至 C2 服务器；部分变种在回传完成后自动清除本地落地痕迹，直接为勒索软件与云横向渗透提供高权限初始入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **无漏洞机制绕过（ClickFix 范式）**：借助系统自带终端与网络下载管道在内存中直接拉取并运行远端脚本，规避传统磁盘安装包校验，使仅依赖签名与软件隔离标记的防御架构失效。
* **合法公证与体积膨胀伪装**：通过滥用真实 Apple Developer Team ID（`GNJLS3UYZ4`，事后已被苹果吊销）为恶意 DMG 完成代码签名与官方公证，并向镜像内填充无关 LibreOffice PDF 文档使体积膨胀至 25.5 MB 以规避沙箱启发式检测；安装包内仅留轻量化辅助模块，运行时再远端解码获取核心窃密逻辑。
* **持久化与反分析设计**：SHub 变种注册仿冒 Google 更新组件的用户态自启动项（绕过仅限制系统目录修改的 SIP 保护边界），依托时间间隔文件控制单小时内不重复运行，并结合内存态脚本执行与外传后自删机制降低静态查杀与事件响应可见度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [CSA Research Note: MacSync Campaigns via 250+ Compromised WordPress Sites Impersonating OpenAI Atlas & Notarized Gatekeeper Bypass - Cloud Security Alliance](https://labs.cloudsecurityalliance.org/research/csa-research-note-macsync-clickfix-macos-ai-tool-infostealer)
