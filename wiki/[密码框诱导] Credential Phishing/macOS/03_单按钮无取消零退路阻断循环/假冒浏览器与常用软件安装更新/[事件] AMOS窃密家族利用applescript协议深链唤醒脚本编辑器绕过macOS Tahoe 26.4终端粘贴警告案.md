# [事件] AMOS窃密家族利用applescript协议深链唤醒脚本编辑器绕过macOS Tahoe 26.4终端粘贴警告案

* **攻击类型**：macOS 社会工程与脚本执行诱导（ClickFix 变体 · 利用 `applescript://` 协议深链唤醒 Script Editor 绕过终端粘贴拦截 · MaaS 窃密木马）
* **活跃时间与地区**：2026 年 7 月 – 9 月（Point Wild 报告发布于 2026 年 10 月 1 日；Unit 42 记录样本感染于 2026 年 7 月 31 日与 8 月 5 日；Hunt.io 集群持续活跃；Odyssey 同源变体峰值报导于 2026 年 7 月 8 日） · 全球（重点针对美国、欧盟及加拿大用户并规避独联体 CIS 国家；同源家族覆盖 100+ 国家/地区） · 定量指标：Point Wild 于 2026 年 Q3 共处理 **37,898** 个 macOS 恶意样本，其中 **Trojan + Infostealer 占比 54.2%（20,524 个）**，PUA 占 40.8%（15,450 个），Backdoor 占 2.9%（1,093 个）；AMOS 系谱为 **VirusTotal 提交量排名第一**的 macOS 家族；其衍生分支 Odyssey Stealer 在 Moonlock 统计中占窃密检测量的 **62.7%**；假 Homebrew / TradingView / LogMeIn 钓鱼集群共发现 **85+ 个钓鱼域名**。
* **涉事软件与样本**：
  * **恶意家族**：Atomic macOS Stealer（AMOS）系谱（含同一代码血缘的衍生分支 Odyssey Stealer（前身 Poseidon，开发者代号 `Rodrigo4`）、SHub Stealer / SHub.Loader（含 SHub Reaper，在最新 stager 遥测中占 90.7%））
  * **伪装载体与诱饵**：假冒 `macOS toolkit` 安装指南页面（如 `getmacoscloud[.]com`）、破解创意软件（cracked creative software，诱饵文件名占比第 1）、AI 开发者工具假安装包（诱饵文件名占比第 2）、假 Homebrew / TradingView / LogMeIn 站点、假 CAPTCHA 与假系统工具告警
  * **利用协议与系统机制**：`applescript://` 自定义 URI 协议深链唤醒系统内置 `Script Editor`（脚本编辑器）、`osascript`、`zsh` 二阶段加载器（`base64` + `gzip` 解码并 `eval` 执行）、伪造系统密码弹窗、ZIP 数据打包回传；针对并绕过 **macOS Tahoe 26.4** 引入的终端剪贴板粘贴告警（`“Possible malware, Paste blocked”`）
  * **目标资产**：1Password 保险库目录、Telegram 会话数据、Discord Token、加密货币钱包文件（同源分支涵盖 16+ 钱包应用并可替换为 drainer）、浏览器凭据与自动填充数据、SSH/云凭证/Docker 配置
  * **基础设施与哈希**：快速轮换的 C2 域名（Unit 42 7 月 31 日与 8 月 5 日感染样本；部分基础设施与 Windows 端共享）；原始趋势报告未披露具体样本 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（恶意广告、SEO 投毒与品牌账号劫持投放 ClickFix 诱饵）

* **行为序列与强迫交互**：
  1. 攻击者与下游分发团队（traffers）租用共享投放基础设施，围绕开发者（持有 GitHub token、npm token、云密钥、SSH 密钥）和创意/知识工作者（持有企业数据与内网管理员会话）高频检索的软件名称搭建高仿钓鱼站，包括 85+ 个假冒 Homebrew、TradingView 与 LogMeIn 的钓鱼域名，以及假冒 `macOS toolkit` 安装指南页面 `getmacoscloud[.]com`（Unit 42 于 2026 年 8 月 5 日捕获最新 AMOS 感染）。
  2. 除搜索引擎投毒与恶意广告外，攻击者亦借助已被劫持的认证账号投放推广（例如 2026 年 9 月 6–15 日已认证的 HBO Max Reddit 账号被劫持后用于投放假 macOS 应用付费广告，经 ClickFix 手法投递窃密木马）。
  3. 受害者进入页面后，假 CAPTCHA、假下载屏幕或假系统工具通知立即拦截正常访问流程，声称当前存在故障或校验未通过，要求用户按步骤操作以继续。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术 · ClickFix 虚假前置检查与安装指引】**
> * 页面通过假 CAPTCHA、假下载屏或假系统工具通知向访客声称“在继续操作之前有某项问题需要修复”（"tells the visitor something needs fixing before they can continue"）。
> * 在 `getmacoscloud[.]com` 等站点伪装为 `macOS toolkit` 安装指南，或在假冒 Homebrew、TradingView、LogMeIn 站与破解创意软件/AI 开发工具下载页提供“配置/修复”指引。

![阶段 1 实景（报告原图）：Point Wild 2026年Q3处理的37,898个macOS恶意样本分类占比图（Trojan+Infostealer占54.2%）](../../../../assets/report_screenshots/p1_perm/www-pointwild-com-32bf87b08e_ef70dfb8.png)

#### 阶段 2：诱导触发 `applescript://` 深链（规避 Gatekeeper 与 macOS Tahoe 26.4 终端粘贴警告）

* **行为序列与强迫交互**：
  1. 由于 Apple 的 Gatekeeper、公证（Notarization）与 XProtect 仅在应用程序（`.app`）启动时检查签名与公证状态，AMOS 等 2026 年 Q3 主流 macOS 窃密家族完全避开传统的 `.app` 启动路径，转而诱导受害者以自身账户权限直接执行脚本，因此无需任何软件漏洞利用（no exploit required）。
  2. 在传统 ClickFix 攻击中，网页会将一段短 Shell 命令预写入系统剪贴板并诱导用户粘贴到 Terminal（终端）运行；但在报告统计周期内，苹果在 **macOS Tahoe 26.4** 推出了原生缓解机制——当检测到来自剪贴板的 Terminal 粘贴操作时，系统弹窗拦截并提示 `“Possible malware, Paste blocked”`。
  3. 为即时绕过 macOS Tahoe 26.4 的终端粘贴告警，AMOS 家族在假 `macOS toolkit`、破解软件及假 Homebrew 诱饵中改用 **`applescript://` 协议深链**，诱导用户点击后直接唤醒 macOS 系统内置的 **Script Editor（脚本编辑器）** 并在其中触发执行恶意脚本，彻底避开 Terminal 粘贴拦截点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 `applescript://` 诱饵页面按钮的逐字原文。

#### 阶段 3：端内强迫交互、环境侦察与伪造系统密码弹窗

* **行为序列与强迫交互**：
  1. 恶意 AppleScript 被触发执行后（或由同源链条经 `osascript` 调用），初始脚本拉取第二阶段 **`zsh` 加载器**，将 `base64` 编码并经 `gzip` 压缩的载荷解码后通过 `eval` 执行。
  2. 载荷在执行窃密前先对主机进行指纹侦察（fingerprinting）：检测 macOS 系统版本、主机已安装的安全工具以及虚拟机/沙箱环境指标，若命中分析环境则中止后续动作。
  3. 通过侦察后，AMOS 家族（以及共用其架构的 Odyssey、SHub 等衍生分支）弹出**伪造的 macOS 系统密码输入框（fake password prompt）**，诱导受害者输入本地登录密码，整个执行过程不在宿主机产生明显异常症状。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段伪造系统密码弹窗的逐字文本。

#### 阶段 4：本地凭证收割、钱包替换与静默外传

* **行为序列与强迫交互**：
  1. 载荷直接访问 macOS 上已知的敏感数据文件路径，集中收割 **1Password 保险库目录（vault directory）**、**Telegram 会话数据**、**Discord Token**、**加密货币钱包文件**，以及各类浏览器存储的凭据与自动填充（autofill）数据；同源分支（如 Odyssey）还会额外搜集 SSH、云平台与 Docker 配置，并将合法桌面钱包替换为带资产盗转功能的恶意版本（drainers）。
  2. 窃取到的凭证与钱包数据被打包为 **ZIP 归档**，静默上传至快速轮换的 C2 基础设施（部分 C2 与同运营者的 Windows 攻击活动共享服务器）。
  3. 由于感染过程几乎无可见异常，多数受害者直到失窃凭证出现在地下“logs”交易市场或收到金融欺诈警报时才察觉被入侵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac Malware Trend Report Q3 2026: AMOS Script Editor applescript:// Bypass of macOS Tahoe 26.4 Paste Warning](https://www.pointwild.com/threat-intelligence/mac-malware-trend-report)
