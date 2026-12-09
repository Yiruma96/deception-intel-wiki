# [事件] Red Canary谱系溯源揭示Poseidon转售改名Odyssey并与Atomic Stealer共享内置AppleScript绕检索密架构案

* **攻击类型**：高危权限诱导 / macOS Gatekeeper 交互绕过与 Paste-and-Run 信息窃取家族演化
* **活跃时间与地区**：2024 年秋季前活跃 → 2024 年 10 月苹果修补 Gatekeeper 漏洞且 Poseidon 转售后沉寂至 2025 年 3 月 → 2025 年 3 月至 9 月以 Odyssey 名义复出并与 Atomic 同步迭代，2025 年 10 月 9 日披露 · 全球 macOS 用户与加密货币持有者
* **涉事软件与样本**：核心窃密家族 `Atomic Stealer (AMOS)`、`Poseidon Stealer` 及其转售更名后的 `Odyssey Stealer`（Poseidon 原开发者代号 `Rodrigo4`）；伪装载体涵盖含引导背景图的恶意 DMG 磁盘镜像、仿冒 `Homebrew` 官网、恶意 GitHub 仓库及远程 `bash` 脚本；核心依赖 macOS 原生 `AppleScript` 与 `launchd` 服务框架。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：投放范式演进——从 DMG 图文绕过到 Paste-and-Run 诱骗

* **行为序列与强迫交互**：
  1. **2024 年 10 月前（Gatekeeper 右键绕过期）**：Atomic Stealer 与 Poseidon 通过恶意 DMG 磁盘镜像分发，利用旧版 macOS 允许右键打开绕过 Gatekeeper 校验的机制诱导用户手动放行未公证程序。
  2. **2025 年 3 月后（ClickFix / Paste-and-Run 转型期）**：苹果在 2024 年 10 月封堵右键绕过后，攻击者转向搭建仿冒 Homebrew 等知名包管理器官网或 GitHub 仓库，诱骗用户将伪装成软件安装步骤的终端指令直接复制粘贴运行，无需落地传统可执行二进制文件即可触发脚本执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 早期分发 Atomic Stealer 的恶意 DMG 挂载窗口背景图包含明确图文指引，诱导受害者右键点击应用图标并选择 `"Open"`（“打开”）而非直接双击，以绕过 Gatekeeper 安全拦截提示。
> * 2025 年 3 月后的仿冒 Homebrew 站点与恶意代码仓库页面则提示受害者复制看似正常的安装命令并粘贴至 macOS 终端运行。

#### 阶段 2：绕过安全拦截与反沙箱环境甄别

* **行为序列与强迫交互**：
  1. 终端直接拉取并解释执行远程脚本，绕过面向磁盘可执行文件的 Gatekeeper 机制。
  2. 新一代变种在运行核心载荷前执行环境校验：Odyssey 等样本检测系统用户名以识别自动化分析沙箱（如 VirusTotal 沙箱名 `maria`、`jackiemac` 及 Triage 沙箱名 `root`）；新版 Atomic Stealer 则检测处理器架构，主动拒绝在常见于沙箱环境的 Intel 处理器机型上运行，仅针对 Apple Silicon（ARM）真实消费端设备释放完整恶意行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：共享 AppleScript 窃密核心与持久化远控

* **行为序列与强迫交互**：
  1. 三大家族在核心数据采集阶段高度同构，均以 macOS 原生 AppleScript 引擎驱动自动化窃取，集中搜刮浏览器扩展数据（含 Cookie、会话令牌与缓存凭据）、加密货币钱包文件以及桌面、文档等常见用户目录敏感资料。
  2. Odyssey 复出后新增基于 macOS `launchd` 守护进程的开机自启驻留机制及僵尸网络远控组件，支持持续监视与多阶段任务下发；Atomic Stealer 随后迅速跟进集成同类能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：家族差异化封装与数据回传

* **行为序列与强迫交互**：
  1. 采集数据经本地暂存打包后通过 `curl` 外传至各自 C2 服务器；尽管核心 AppleScript 逻辑近乎一致，但两支系在请求头命名规范、暂存归档文件名与服务端路径风格上保留了可区分的微弱指纹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **高度重叠的 AppleScript 基因架构**：Atomic、Poseidon 与更名演进后的 Odyssey 在指令序列、数据提取方式与整体代码结构上高度一致，缺乏 C2 情报时仅凭宏观端侧行为难以直接归因区分。
* **端侧细粒度归因差异**：Red Canary 归纳两支系在细节特征上存在稳定区分点——例如外联 HTTP 请求头大小写与自定义字段习惯不同（Atomic 常见大写 `BuildID` 与通用用户头，Poseidon/Odyssey 常见小写 `buildid`、指定用户名及特定自定义头），同时本地暂存归档、驻留 plist 文件名与服务端资源路径命名风格各有偏好。
* **面向真实消费设备的反分析演进**：从通用沙箱用户名黑名单进一步升级为针对 Intel 与 Apple Silicon 的硬件架构筛选，反映出 macOS 窃密生态针对云端自动化分析环境的主动对抗趋势。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Distinguishing Atomic, Odyssey (Rebranded Poseidon), and Poseidon Stealers on macOS: AppleScript as Universal Language of Compromise - Red Canary](https://redcanary.com/blog/threat-intelligence/atomic-odyssey-poseidon-stealers)
