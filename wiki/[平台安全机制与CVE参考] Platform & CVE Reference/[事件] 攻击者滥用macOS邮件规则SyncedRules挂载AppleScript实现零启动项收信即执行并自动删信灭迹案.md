# [事件] 攻击者滥用macOS邮件规则SyncedRules挂载AppleScript实现零启动项收信即执行并自动删信灭迹案

* **攻击类型**：macOS 隐蔽持久化与系统机制寄生（高危权限诱导 / 滥用原生邮件规则与 AppleScript 执行，涉及持久化与防御规避）
* **活跃时间与地区**：该技术路线最早公开于 2016 年 10 月，并在 macOS Sonoma、Sequoia 等现代版本攻防与检测体系中持续归档（HackTricks 与 MITRE ATT&CK 行为检测库收录） · 面向全球 macOS 终端 · 原文为持久化机制与检测研究，未披露单一发案量或涉案金额
* **涉事软件与样本**：
  * **滥用原生应用与机制**：macOS 原生邮件客户端 `Mail.app`（`com.apple.mail`）的邮件过滤规则引擎（“Run AppleScript”与自动删除动作）、AppleScript 执行框架及 macOS TCC（完全磁盘访问 Full Disk Access 与自动化控制）
  * **关键配置与脚本位置**：本地邮件规则配置（`SyncedRules.plist` 及状态配置 `RulesActiveState.plist`）、iCloud 同步规则配置（`ubiquitous_SyncedRules.plist`，优先级高于本地规则）以及 Mail 专用应用脚本目录（`~/Library/Application Scripts/com.apple.mail/` 下的 `.scpt` 文件）
  * **样本哈希**：原文为机制分析与检测研究，未关联具体恶意样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：初始落地与权限条件获取

* **行为序列与强迫交互**：
  1. 攻击者先通过钓鱼投递或伪装工具诱导受害者在已配置邮箱账户的 macOS 终端运行初始载荷。
  2. 在现代 macOS 环境下，外部进程直接修改 Mail 规则或应用脚本受到 TCC 机制与完全磁盘访问（Full Disk Access）限制，攻击者通常需诱导用户批准相关系统授权（或配合关闭 `Mail.app` 后实施配置篡改）以具备写入条件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：恶意脚本置入与邮件规则篡改

* **行为序列与强迫交互**：
  1. 攻击者将恶意 `.scpt` AppleScript 载荷置入 `Mail.app` 专用的应用脚本目录（`~/Library/Application Scripts/com.apple.mail/`）。
  2. 随后篡改本地邮件规则配置（`SyncedRules.plist`）或优先级更高的 iCloud 同步规则配置（`ubiquitous_SyncedRules.plist`），并确保规则在状态配置中处于启用状态。
  3. 注入的规则设定为匹配特定暗号主题行（crafted subject line），命中后依次执行“运行 AppleScript（Run AppleScript）”与“删除该邮件（Delete）”两项动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：零常规启动项潜伏与规避审计

* **行为序列与强迫交互**：
  1. 完成规则挂载后，攻击者无需创建任何 `LaunchAgents`、`LaunchDaemons` 或 `Login Items` 开机自启动项，且终端在非触发时段无常驻恶意进程。
  2. 仅围绕传统自启动目录进行排查的端点安全扫描工具难以察觉该寄生式持久化通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：暗号邮件远程触发与自动删信灭迹

* **行为序列与强迫交互**：
  1. 当受害者 Mac 处于运行状态且 `Mail.app` 接收邮件时，攻击者按需向目标邮箱发送包含预设暗号主题的触发邮件。
  2. `Mail.app` 收到来信瞬间自动匹配隐藏规则，直接在 Mail 自身已获信任的进程上下文中拉起对应 AppleScript 载荷实现远程按需代码执行。
  3. 规则同步自动删除该触发邮件，清除收件箱中的来信痕迹，降低受害者察觉与事后取证的概率。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **非典型持久化寄生**：利用 `Mail.app` 原生自动化规则替代传统自启动项，使恶意逻辑与合法邮件客户端生命周期绑定，规避常规持久化清单核查。
* **本地与云端双规则优先级**：macOS 邮件规则同时涉及本地配置与 iCloud 同步配置，后者具有更高优先级，进一步增加了静态核查与清理的隐蔽性。
* **收信触发与痕迹自毁联动**：通过“特定主题匹配 + 执行脚本 + 删除触发信”的组合动作，将外部控制信道隐藏于正常邮件收发流量之中。
* **系统权限边界与防御视角**：现代 macOS 通过 TCC 与完全磁盘访问对外部进程篡改 Mail 数据施加强约束；防御侧需重点监控邮件规则配置文件的非预期变更、Mail 应用脚本目录的异常写入，以及由邮件上下文派生的异常 AppleScript 执行与邮箱清理行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Persistence Beyond LaunchAgents: Apple Mail SyncedRules.plist & Application Scripts Execution - HackTricks](https://hacktricks.wiki/en/macos-hardening/macos-auto-start-locations.html)
  * [MITRE ATT&CK macOS Behavioral Analytics for Unauthorized Script & Daemon Execution - MITRE](https://attack.mitre.org/analytics)
