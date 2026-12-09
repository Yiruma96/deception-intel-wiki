# [事件] MITRE ATT&CK macOS Launch Daemon 持久化规范：系统级登录前高权限自启与弱权限目录劫持

* **攻击类型**：持久化（Persistence）与权限提升（Privilege Escalation）——创建或修改系统进程（Create or Modify System Process）：利用系统级守护进程配置实现登录前高权限驻留与可执行文件劫持
* **活跃时间与地区**：规范条目创建于 2020-01-17、最近更新于 2025-10-24（Version 1.3） · 全球 macOS 终端环境（原规范未披露单一事件发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **受滥用系统机制与配置对象**：macOS `launchd` 系统守护进程框架、系统守护进程目录（`/System/Library/LaunchDaemons/`、`/Library/LaunchDaemons/`）、属性列表配置键（`Label`、`Program`、`RunAtLoad`）以及受第三方软件配置影响的弱权限可执行目录（如全局可写的 `/usr/local/bin`）
  * **关联恶意软件与攻击活动**：3CX 供应链攻击（AppleJeus / POOLRAT）、APT38、Bundlore、COATHANGER、Dacls、Green Lambert、LoudMiner、OSX_OCEANLOTUS.D、REPTILE、ThiefQuest、XCSSET（原始规范未披露具体包名、签名证书或 SHA-256/MD5 哈希，亦无关联本地样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高权限落地或弱目录权限条件利用

* **行为序列与强迫交互**：
  1. 注册系统级 Launch Daemon 通常要求攻击者先行取得管理员权限；但在第三方包管理器等软件将系统可执行目录配置为全局可写的环境下，低权限攻击者亦可借修改既有守护进程所引用的可执行文件实施路径劫持。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：植入伪装系统守护进程或替换目标二进制

* **行为序列与强迫交互**：
  1. 攻击者在 `/Library/LaunchDaemons/` 中写入配置了任务标识、恶意程序路径及加载即启动属性的属性列表文件，并仿冒系统或良性组件名称进行伪装（如 LoudMiner、OSX_OCEANLOTUS.D、ThiefQuest）；在目录权限失陷场景下，则直接替换既有合法守护进程指向的二进制载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统初始化阶段登录前静默高权限启动

* **行为序列与强迫交互**：
  1. 在 macOS 开机初始化阶段、任意用户尚未登录系统之前，`launchd` 即自动读取守护进程配置并在后台无交互地拉起关联程序，使恶意载荷直接继承管理员权限并作用于全机所有用户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：底层持久化控制与防御加固边界

* **行为序列与强迫交互**：
  1. 借助系统级守护进程，攻击者实现长期后门驻留、定时与控制基础设施通信、系统级矿机运行及远程访问通道开启（如 AppleJeus/POOLRAT、COATHANGER、XCSSET）。防御侧应严格收紧用户账户与提权边界，持续审计第三方软件引起的敏感目录写权限异常，并将 `/Library/LaunchDaemons/` 配置文件变动与高权限 `launchd` 子进程执行纳入联合监测。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Create or Modify System Process: Launch Daemon, Sub-technique T1543.004 - MITRE ATT&CK](https://attack.mitre.org/techniques/T1543/004)
