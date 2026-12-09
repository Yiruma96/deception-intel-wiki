# [事件] Unit 42披露XCSSET v40锁死XProtect规则库并在被拒时主动重置TCC数据库伪装Xcode重弹首次自动化授权弹窗案

* **攻击类型**：macOS 开发者供应链木马 · 防护削弱、TCC 权限疲劳重置与浏览器/IM 劫持（防御规避 / 持久化 / 凭据窃取）
* **活跃时间与地区**：2026 年 4 月初/中旬现身首波攻击，2026 年 5 月初推出次波功能升级，2026 年 7 月 31 日由 Unit 42 披露 · 全球 Apple 开发者生态，其中南亚地区开发者遭遇显著高发攻击 · 潜伏于数十个合法应用的 Xcode 工程中（波及数千名活跃用户）；全套含 17 个功能模块；C2 端约 40 个预养域名跨 4 批注册，单主机 24 小时内观测到 8 个不同多态加载器哈希
* **涉事软件与样本**：恶意家族 `XCSSET v40`（`boot` 主调度器、`stats`、`settings_app`、`finder_app`、`persist`、`chrome_remote`、`tdesktop` 等 17 个模块）；感染载体 `Xcode`（`.xcodeproj` 构建脚本与 Git 仓库）；伪装目标 `System Settings`（`Settings.app`）、`Finder`、`Xcode`、`Terminal`、`Reminders`、`SimulatorTrampoline`；劫持与替换目标 `Google Chrome`（CDP 后门）、`Telegram.app`（本地临时自签名替换）、`Firefox`、`Safari`、`Apple Notes`、`MetaMask`；高危权限与对抗目标 macOS TCC（`AppleEvents` 自动化）、`XProtect`（`XPdb` 规则库）、`SoftwareUpdate`、`CloudTelemetryService`、`defaults` 偏好系统；C2 设施为约 40 个仿冒 CDN/科技属性的 `[.]ru` 与 `[.]in` 域名（如 `applecdn[.]ru`、`amzndev[.]in`、`googlenets[.]ru` 等），关联共享 SSL 指纹 `6e480d648fa1b70612f5d198a66875e28847547d`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：开源 Xcode 工程投毒与本地构建触发

* **行为序列与强迫交互**：
  1. 攻击者将多态混淆的初始下载逻辑植入 GitHub 上数十个合法项目的 `Xcode` 工程配置文件（构建配置与运行脚本阶段），并通过升级后的蠕虫模块（`replicator_finder`、`zip_infect_finder`、`git_finder`）递归感染受害主机上所有本地 Xcode 工程、`.zip` 归档及 Git 钩子。
  2. 当苹果开发者克隆并在本地编译构建受污染工程时，隐藏的构建期脚本自动触发并与 C2 建立首轮通信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：GitHub 上遭 XCSSET v40 投毒的合法 Xcode 工程文件，红框处为嵌套混淆的构建配置载荷](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--49667a81de_48551133.png)

#### 阶段 2：多阶段无文件内存加载与反虚拟机筛查

* **行为序列与强迫交互**：
  1. 初始载荷通过四阶段流水线完成系统指纹采集、硬件特征识别及临时加载器部署，并在 `boot` 核心调度模块进入内存驻留循环后立即清除磁盘上的暂存文件以压缩取证痕迹。
  2. `stats` 模块在早期阶段校验 CPU 与硬件元数据以判定主机是否为虚拟机（仅对判定为物理机的终端继续下发后续核心模块，规避自动化沙箱分析）；同时木马滥用 macOS `defaults` 偏好配置系统存储加密载荷，结合 Git 钩子、LaunchDaemon、`.zshrc` 与 Dock 项维持无文件化复染。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：XCSSET v40 四阶段完整感染链与内存模块加载架构图](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--49667a81de_cbf9cb8c.png)

#### 阶段 3：削弱端侧防线与拒权重置 TCC 疲劳诱授

* **行为序列与强迫交互**：
  1. 木马通过 `settings_app` 等模块系统性瘫痪 macOS 原生安全机制：关闭 `SoftwareUpdate` 更新通道以阻断 XProtect、MRT、TCC 与快速安全响应更新；循环干扰 `CloudTelemetryService` 切断向苹果上报端侧安全遥测；派生独立进程对 `XProtect` 的 YARA 规则库（`XPdb`）施加独占文件锁，阻止新签名落盘。
  2. 针对 macOS TCC 自动化权限，早期版本在用户点击拒绝后会直接中止模块；而 `XCSSET v40`（`finder_app` 模块）在权限遭拒后会主动清空 `AppleEvents` 对应的 TCC 决策记录，并伪装为 `System Settings` 或 `Xcode`（另可伪造 `Finder`、`Terminal`、`Reminders`、`SimulatorTrampoline` 等应用包）重新发起自动化请求，诱使系统将其视作“首次授权”反复重弹原生同意对话框，直至开发者误点放行。
* **真实诱骗原话 / 界面文案**：原文未披露自定义诱导文字，木马通过重置 TCC 决策并伪装 `System Settings` 或 `Xcode` 身份借壳触发 macOS 原生首次自动化授权弹窗。

#### 阶段 4：浏览器 CDP 劫持与木马化 Telegram 替换窃密

* **行为序列与强迫交互**：
  1. 针对浏览器，`chrome_remote` 模块将正版 `Google Chrome` 包装在恶意启动脚本内：每次用户打开浏览器时先确保 `boot` 调度器存活，再以开启本地 Chrome DevTools Protocol（CDP）调试接口的方式启动浏览器，并拉起后台助手组件建立与 C2 的持久化 WebSocket 通道，在新标签页加载前动态注入脚本以截获网络流量、盗取密码管理器自动填充凭据、篡改 `MetaMask` 加密货币交易地址，甚至监听特定控制台事件将其转发为宿主机系统命令执行。
  2. 2026 年 5 月新增的 `tdesktop` 模块直接下载木马化 `Telegram.app`、删除本地正版应用、落盘假冒副本并执行本地临时自签名（ad-hoc code-signing），随后强行终止正在运行的原 `Telegram` 进程，迫使用户重新启动木马版客户端从而获得持久的进程内窃密立足点；其余模块同步窃取 `Firefox` 数据、`Apple Notes` 笔记、剪贴板/键盘输入及指定目录文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：XCSSET v40 基于 Chrome DevTools Protocol（CDP）的浏览器持久化劫持与后门执行链](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--49667a81de_bf68ae58.png)

---

### 真实样本静态逆向与代码对抗特征

* **多层多态与双密钥混淆栈**：C2 服务端每隔数小时重编译一次内存加载器以轮换二进制哈希；下发至内存执行的 AppleScript 模块采用每次传输独立随机 IV 的 AES-256-CBC 加密，并引入入站/出站密钥分离架构（入站密钥内嵌于编译加载器中，防止仅靠网络流量捕获解密核心逻辑）；模块源码级叠加动态字符移位密码与预编译标识符替换，需结合模式匹配与大语言模型辅助方可还原原始模块语义。
* **端侧防御破坏与权限疲劳机制**：综合利用配置通道关闭、云遥测进程抑制、规则库排他文件锁、无文件 `defaults` 偏好键持久化以及拒权即重置 `AppleEvents` TCC 记录触发“首次弹窗”的闭环策略，显著延长驻留周期。
* **防御与缓解要点**：在 macOS 端侧启用行为威胁防护，重点监控异常内存态 `osascript` 执行与 `.xcodeproj` 构建阶段派生进程；保护浏览器启动路径免受未授权文件改写并阻断异常本地 `defaults` 配置域创建；严格审计并隔离非官方公证的临时自签名（ad-hoc）应用及非系统进程对 `XProtect` 数据库与 TCC 重置工具的调用；在研发侧实施开源仓库依赖自动化安全扫描（Google 亦正将 Windows 侧的浏览器 CDP 防护延伸至 macOS）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Xcode Assassin Returns: XCSSET v40 Locking XProtect XPdb, Resetting TCC Upon Denial & Trojanizing Telegram - Unit 42](https://unit42.paloaltonetworks.com/xcsset-v40-malware-analysis)
