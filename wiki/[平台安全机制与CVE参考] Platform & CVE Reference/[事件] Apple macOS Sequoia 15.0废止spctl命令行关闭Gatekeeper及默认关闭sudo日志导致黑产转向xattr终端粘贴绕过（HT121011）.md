# [事件] Apple macOS Sequoia 15.0废止spctl命令行关闭Gatekeeper及默认关闭sudo日志导致黑产转向xattr终端粘贴绕过（HT121011）

* **攻击类型**：系统安全机制变更与终端命令行社工绕过演进（`macOS Sequoia 15.0` 废止 `spctl` 禁用 Gatekeeper、默认在 `sudoers` 配置 `Defaults !log_allowed` 关闭 `sudo` 执行日志、移除第三方 `DirectoryService` 插件支持）
* **活跃时间与地区**：2025 年 8 月 5 日（Apple 官方企业变更文档 HT121011 荷兰比荷卢版发布日期，覆盖 macOS Sequoia 15.0 至 15.6） · 全球 macOS Sequoia 15.0 及以上版本终端 · 官方企业文档未披露在野具体发案数、感染量或涉案金额
* **涉事软件与样本**：涉及系统为 macOS Sequoia（15.0+）；核心机制与命令行组件包括 `spctl`（Gatekeeper 管理工具，Sequoia 15.0 起禁止用于关闭 Gatekeeper）、`sudo` 与 `sudoers` 配置文件（默认包含 `Defaults !log_allowed` 关闭允许日志）、`xprotect`（Sequoia 15.0 新增的管理员/用户手动触发 XProtect 扫描命令）、`socketfilterfw`（取代旧版 `/Library/Preferences/com.apple.alf.plist` 的应用防火墙命令行工具）、`dscl` / `dsimport` 与 `DirectoryService`（移除第三方插件支持并推动迁移至 Platform SSO）；官方文档未披露具体在野窃密木马包名、TeamID、钓鱼域名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与应对 Sequoia 15.0 Gatekeeper 策略收紧

* **行为序列与强迫交互**：
  1. 本条目依据 Apple 官方企业变更文档 HT121011（*Nieuw voor ondernemingen in macOS Sequoia*，荷兰比荷卢版）整理 macOS Sequoia 15.0 在 Gatekeeper 命令行控制与 `sudo` 审计日志上的底层变更及其对终端社工绕过形态的影响；Apple 官方文档本身为系统更新说明，未收录在野恶意安装器或钓鱼页面的具体话术文本。
  2. 根据 HT121011 披露的 `macOS Sequoia 15.0` 系统变更，自该版本起 `spctl` 命令行工具不再允许用于关闭 Gatekeeper（`spctl kan niet langer worden gebruikt om Gatekeeper uit te schakelen`），传统恶意软件诱导用户执行 `spctl` 全局关闭 Gatekeeper 的命令路径正式失效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：投递假安装器或引导转向 Terminal 绕过单文件隔离

* **行为序列与强迫交互**：
  1. 由于 macOS Sequoia 15.0 封堵了通过 `spctl` 命令行全局关闭 Gatekeeper 的途径，加之系统收紧对未签名/未公证应用的交互放行限制，外部恶意载荷投递后若直接双击运行仍会遭遇 Gatekeeper 阻断。
  2. 面对这一系统硬限制，针对 macOS 的社工诱导重心从早期“在终端输入命令通过 `spctl` 关闭系统级 Gatekeeper”，转向在伪装安装指引或网页交互中诱导受害者主动打开 Terminal 终端粘贴命令，对单个落地载荷移除隔离属性或直接通过管道脚本拉取执行，从而在单文件层面规避 Gatekeeper 拦截。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：提权阶段受惠于 macOS 15 默认关闭 sudo 日志的审计盲区

* **行为序列与强迫交互**：
  1. HT121011 同时披露，在 `macOS 15` 中 `sudo` 命令默认未开启允许操作日志记录（`De opdracht sudo in macOS 15 is standaard niet geactiveerd voor logboekregistratie`）；如需为 `sudo` 开启日志，管理员必须手动从 `sudoers` 配置文件中移除 `Defaults !log_allowed` 配置行。
  2. 当恶意载荷落地后进一步诱骗用户输入管理员口令并调用 `sudo` 执行提权、持久化或系统配置修改时，因系统默认启用 `Defaults !log_allowed`，依赖传统 `sudo` 文本日志的终端审计将面临天然盲区。
  3. 同期安全架构变更还包括：应用防火墙设置不再保存于 `/Library/Preferences/com.apple.alf.plist`，改由 `socketfilterfw` 命令行工具管理；`DirectoryService` 移除第三方插件支持并要求迁移至 Platform SSO；管理员与用户可使用新增的 `xprotect` 命令手动触发 XProtect 功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：规避 Gatekeeper 执行与隐匿提权留痕

* **行为序列与强迫交互**：
  1. 在 `macOS Sequoia 15.0+` 环境下，尽管 `spctl` 关闭 Gatekeeper 的旧路径已被系统彻底废止，攻击者通过转向终端粘贴单文件去隔离或脚本执行绕过入口校验，并在提权后借助系统默认的 `Defaults !log_allowed` 降低 `sudo` 文本日志可见性。
  2. 针对上述变化，端侧安全审计需依托 Apple Endpoint Security（ESF）等内核级进程执行与权限监控机制以及 `xprotect` 手动/策略核查，而非依赖默认已关闭的 `sudo` 文本日志。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [What's new for enterprise in macOS Sequoia (spctl & sudo changes, HT121011) - Apple Support](https://support.apple.com/nl-be/121011)
