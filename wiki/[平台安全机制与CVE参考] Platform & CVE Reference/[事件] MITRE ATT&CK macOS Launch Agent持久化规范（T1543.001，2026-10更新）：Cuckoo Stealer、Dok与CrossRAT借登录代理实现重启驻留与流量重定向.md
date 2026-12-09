# [事件] MITRE ATT&CK macOS Launch Agent 持久化规范：登录代理配置滥用与流量重定向机制

* **攻击类型**：持久化（Persistence）与权限提升（Privilege Escalation）——创建或修改系统进程（Create or Modify System Process）：利用用户登录代理机制维持跨重启驻留
* **活跃时间与地区**：规范条目创建于 2020-01-17、最近更新于 2026-11-04（Version 1.5） · 全球 macOS 终端环境（原规范未披露单一事件发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **受滥用系统机制与配置对象**：macOS `launchd` 登录代理服务、属性列表（`.plist`）配置目录（`/System/Library/LaunchAgents`、`/Library/LaunchAgents`、`~/Library/LaunchAgents`）、配置键（`Label`、`ProgramArguments`、`RunAtLoad`、`KeepAlive`、`LimitLoadToSessionType`）及 `launchctl` 服务管理工具
  * **关联恶意软件与攻击活动**：APT38、Bundlore、Calisto、CoinTicker、Contagious Interview（InvisibleFerret）、CookieMiner、CrossRAT、Cuckoo Stealer、Dacls、Dok、FruitFly、GlassWorm、Green Lambert、Keydnap、Komplex、MacMa、macOS.OSAMiner、MacSpy、Mini Shai-Hulud、NETWIRE、OSX_OCEANLOTUS.D、Proton、ThiefQuest（原始规范未披露具体包名、签名证书或 SHA-256/MD5 哈希，亦无关联本地样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始权限落脚与持久化转化

* **行为序列与强迫交互**：
  1. 攻击者在 macOS 主机获得用户级执行权限（或特定情境下的管理员权限）后，利用系统在用户登录时自动加载代理配置的机制，将一次性载荷升级为长期驻留组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：写入伪装命名的 Launch Agent 属性列表

* **行为序列与强迫交互**：
  1. 恶意程序向用户级或系统级 `LaunchAgents` 目录写入包含任务标识与可执行路径参数的属性列表文件，通过配置加载即运行或进程保活属性确保自启，部分变体还会限定仅在图形用户登录会话下触发；为规避人工排查，代理标识常仿冒系统组件或良性软件名称（如 CoinTicker、Green Lambert、MacMa 等）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：随用户登录自动拉起或主动触发加载

* **行为序列与强迫交互**：
  1. 当用户登录系统时，per-user `launchd` 守护进程自动读取代理配置并拉起恶意载荷；攻击者亦可调用系统服务管理命令立即显式加载配置，实现无需等待重启的即时驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持续执行恶意载荷与端侧防护收敛

* **行为序列与强迫交互**：
  1. 代理机制支撑多种长期危害，包括周期性窃密（如 Cuckoo Stealer）、安装双代理实现全机网络流量重定向（如 Dok）、加密货币挖矿（如 CookieMiner）、定时令牌监测及远程后门维持（如 CrossRAT、Dacls、Mini Shai-Hulud、ThiefQuest）。防御侧应通过组策略严格限制代理目录写入权限，并在监测中关联属性文件异常变更、可疑启动参数及登录阶段未签名程序执行行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Create or Modify System Process: Launch Agent, Sub-technique T1543.001 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1543/001)
