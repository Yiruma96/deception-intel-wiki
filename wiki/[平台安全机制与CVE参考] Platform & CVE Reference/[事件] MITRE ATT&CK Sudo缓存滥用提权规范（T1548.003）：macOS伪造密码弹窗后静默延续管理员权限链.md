# [事件] MITRE ATT&CK macOS 与 Linux Sudo 缓存滥用提权规范：凭证时间戳复用与策略篡改

* **攻击类型**：权限提升（Privilege Escalation）——滥用提权控制机制（Abuse Elevation Control Mechanism）：利用 `sudo` 鉴权缓存机制及策略配置绕过二次密码验证
* **活跃时间与地区**：规范条目创建于 2020-01-30、最近更新于 2026-11-03（Version 2.0） · 全球 Linux 与 macOS 终端环境（原规范未披露单一事件发案数、感染量或涉案金额）
* **涉事软件与样本**：
  * **受滥用系统机制与策略对象**：`sudo` 提权工具、时间戳缓存目录（`/var/db/sudo`）、超时窗口参数（`timestamp_timeout`）、终端会话隔离参数（`tty_tickets`）及特权策略文件（`/etc/sudoers`、`/etc/sudoers.d/`）
  * **关联恶意软件与攻击活动**：APT38、BACKUPOSINT v9.0 APEX PREDATOR、CanisterWorm、Cobalt Strike、Dok、Proton、Salt Typhoon、Shai-Hulud、TeamPCP Cloud Stealer（原始规范未披露具体包名、签名证书或 SHA-256/MD5 哈希，亦无关联本地样本）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始会话立足与提权目标锁定

* **行为序列与强迫交互**：
  1. 攻击者在 Linux 或 macOS 终端会话中获得初始脚本或命令执行能力后，将目标转向系统用于最小权限委托的 `sudo` 鉴权体系，试图在不触发用户重复输入口令的情况下获取 `root` 或更高权限上下文。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：探查鉴权缓存窗口与会话隔离状态

* **行为序列与强迫交互**：
  1. 恶意程序检查系统时间戳缓存目录（`/var/db/sudo`）的最近更新状态，评估当前是否仍处于 `timestamp_timeout` 允许的免密缓存周期内，同时探测按终端会话独立计时的 `tty_tickets` 隔离机制是否启用（自 macOS Sierra 起默认开启）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：复用有效缓存或篡改免密策略配置

* **行为序列与强迫交互**：
  1. 若存在未过期缓存或会话隔离未开启，攻击者直接复用既有鉴权窗口静默提权；当已获取写入策略文件的高权限时（如 Dok、Proton、Salt Typhoon、Shai-Hulud 等活动），恶意组件通过改写主策略文件或新增子策略文件来禁用会话隔离并配置免密执行规则，或重启终端会话使策略变更生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默特权执行与防御加固收敛

* **行为序列与强迫交互**：
  1. 借由缓存复用或受损策略，后续持久化、数据窃取或系统破坏操作均可直接以高权限身份执行且不再提示口令。防御侧应保持 `tty_tickets` 隔离启用、将 `timestamp_timeout` 设为 `0` 以强制每次提权鉴权，并对策略文件实施严格权限管控与高频异常提权行为关联审计。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Abuse Elevation Control Mechanism: Sudo and Sudo Caching, Sub-technique T1548.003 - Enterprise | MITRE ATT&CK](https://attack.mitre.org/techniques/T1548/003)
