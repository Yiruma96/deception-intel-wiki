# [事件] MITRE ATT&CK macOS Emond 事件守护进程滥用技术规范（2026-11 更新）：事件触发提权与持久化机制

* **攻击类型**：MITRE ATT&CK 战术类别为 Privilege Escalation（权限提升）与 Persistence（持久化），父技术类别为 Event Triggered Execution（事件触发执行）；通过滥用 macOS 事件监控守护进程实现隐蔽驻留与提权。
* **活跃时间与地区**：规范创建于 2020-01-24，最后更新于 2026-11-03（v1.1）；适用平台为 macOS（全球范围）。原文为机制规范，未披露具体在野发案数、感染量或涉案金额。
* **涉事软件与样本**：
  * 涉事系统组件与关键路径：事件监控守护进程（Event Monitor Daemon，`/sbin/emond`）、Launch Daemon 配置 `/System/Library/LaunchDaemons/com.apple.emond.plist`、规则目录 `/etc/emond.d/rules/`（plist 规则文件）及队列目录 `/private/var/db/emondClients`（原文未列举特定恶意软件家族或样本哈希，无本地样本归档）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：写入自定义事件触发规则

* **行为序列与强迫交互**：
  1. 在具备相应写入权限（如管理员权限）的条件下，攻击者向 `/etc/emond.d/rules/` 目录写入 plist 格式的事件规则文件。
  2. 规则内容用于定义规则名称、需监听的事件类型（例如系统启动或用户认证）以及触发后执行的动作（例如运行系统命令或发送邮件）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：满足守护进程队列启动条件

* **行为序列与强迫交互**：
  1. 根据 Launch Daemon 配置文件 `/System/Library/LaunchDaemons/com.apple.emond.plist` 的定义，若 `QueueDirectories` 路径 `/private/var/db/emondClients` 下不存在文件，`emond` 服务将不会启动。
  2. 攻击者在该队列目录中放置文件，使系统原生的 `emond` 服务满足自动拉起条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：事件驱动 Root 执行与防御缓解

* **行为序列与强迫交互**：
  1. 当系统重启或发生用户认证等预定事件时，`/sbin/emond` 由 Launch Daemon 以 root 权限启动并解析规则，进而执行恶意指令，完成由管理员向 root 的权限提升及持久化驻留。
  2. 防御侧可通过移除对应的 Launch Daemon 配置禁用 `emond` 服务，并重点监控 `/etc/emond.d/rules/` 与 `/private/var/db/emondClients` 的非授权文件创建或修改，同时关联 `/sbin/emond` 在系统启动及登录期间派生的异常子进程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Event Triggered Execution: Emond, Sub-technique T1546.014 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1546/014)
