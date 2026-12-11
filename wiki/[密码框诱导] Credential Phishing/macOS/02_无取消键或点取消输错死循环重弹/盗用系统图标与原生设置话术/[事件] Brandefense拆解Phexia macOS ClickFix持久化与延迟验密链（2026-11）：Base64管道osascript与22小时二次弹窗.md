# [事件] Brandefense拆解Phexia macOS ClickFix持久化与延迟验密链（2026-11）：Base64管道osascript与22小时二次弹窗

* **攻击类型**：ClickFix 恶意复制粘贴社工投毒（MITRE `T1204.004`）+ macOS 模块化后门与信息窃密木马（Backdoor & Infostealer）— 无磁盘明文脚本的 Base64 管道 `osascript` LaunchAgent 持久化、EtherHiding（Polygon 区块链智能合约 Dead Drop Resolver）链上 C2 寻址、仿冒系统偏好设置密码框延迟验密及多维凭据打包外传
* **活跃时间与地区**：2025 年底首次投入在野使用，2026 年初以来感染量持续攀升；2026 年 5 月测试 Polygon 链上解析、5 月底至 6 月初完成武器化，2026 年 6 月 14 日至 10 月 27 日共计观测到 14 个轮换 C2 域名（7 月 6 日观测到误植域名传播链路，10 月 20 日新增 `init` 应用列表采集任务，10 月 27 日观测到重复感染共存与第二个智能合约）；WithSecure W/Labs 于 2026 年 11 月 4 日首发技术分析报告，Brandefense 于 2026 年 11 月 5 日发布完整拆解 · 全球 macOS 终端（WithSecure 未公开具体受害者数量与总构建数，披露了 8 个波次投递域名、14 个控制域名、2 个 Polygon 智能合约及 4 个公共 RPC 端点）
* **涉事软件与样本**：
  * **恶意家族**：Phexia（商业化售卖给多个威胁行为体的模块化 macOS 后门与窃密程序）
  * **入口与分波次载荷脚本**：`update.sh`（最常见）、`script.sh`、`clear-cache.sh`、`Terminal.sh`（依托 8 个随波次轮换的投递主机分发）
  * **持久化 LaunchAgent 与本地工件**：用户级 `LaunchAgents` 目录下的 `.plist` 文件（2026 年 6 月至 9 月中旬标签前缀为 `com` + 16 位小写字母；2026 年 10 月起变更为仿冒苹果系统组件的 `com.Apple` + 16 位小写字母）；用户主目录下隐藏文件 `.passphrase`（明文口令）与 `.txid`（构建标识）
  * **链上 C2 与功能模块**：Polygon 智能合约函数 `getServerURL()`（选择器 `0x2686ecea`）；远控与窃密模块 `bmodule`、`smodule`（全量窃密）、`lmodule`（轻量窃密）、`ledger`、`shell` 及 `init`；挖矿载荷为来自官方 GitHub Releases 的 `XMRig v6.26.0`（macOS arm64），工作目录伪装为 `rigupdater` 或 `applecomlistupdate`
  * **重点窃取目标**：macOS 登录钥匙串（`login.keychain-db`）、Chrome/Edge/Brave/Opera/Vivaldi 的 Safe Storage 密钥及配置文件（`Cookies`、`History`、`Login Data`、`Web Data`）、Safari `Cookies.binarycookies`、LastPass 与 NordPass 扩展 IndexedDB 数据、桌面加密货币钱包目录探测，以及 `system_profiler` 软硬件与公网 IP 信息

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix 网页诱骗复制粘贴与终端管道执行

* **行为序列与强迫交互**：
  1. 攻击者通过误植域名（typosquatted domains，如 2026 年 7 月 6 日观测到的传播路径）、伪造购物列表或虚假 CAPTCHA 验证页面发起 ClickFix 社工诱导（由于依赖受害者自行粘贴命令执行，整个初始入侵无需利用任何 macOS 软件漏洞）。
  2. 受害者被诱导复制页面给出的短命令并在 macOS「终端」（Terminal）中粘贴执行：该命令以静默模式调用 `curl` 从随机子域名拉取 Shell 脚本（如 `update.sh`、`script.sh`、`clear-cache.sh`、`Terminal.sh`），并直接通过管道送入 `bash` 执行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（ClickFix 终端执行诱导）】**
> * ClickFix 诱导页面向访客展示操作指引，要求用户自行复制指定命令并粘贴至 macOS Terminal 中执行，以完成所谓的验证或修复流程。

#### 阶段 2：AppleScript 投放器落地无文件化 Base64 管道持久化

* **行为序列与强迫交互**：
  1. Shell 脚本随即通过 `osascript` 启动一个 AppleScript 投放器，在当前用户的 `LaunchAgents` 目录下写入持久化 `.plist` 文件，将 `KeepAlive` 设为 `true`（早期版本还同时设置 `RunAtLoad`），随后对该文件依次执行 `launchctl unload` 与 `launchctl load` 完成即刻加载与重复运行刷新。
  2. 该 `.plist` 的 `ProgramArguments` 调用 `/bin/bash` 执行一条内嵌命令：在运行时直接解码内部嵌入的 Base64 载荷，并将解码结果通过管道喂给 `osascript` 执行——因此磁盘上仅残留 `.plist` 属性表，完全不存在任何明文可读的恶意脚本文件。
  3. 标签命名随时间演进伪装：2026 年 6 月至 9 月中旬版本使用 `com` 加 16 位小写字母；自 2026 年 10 月起升级为仿冒系统项的 `com.Apple` 加 16 位小写字母，且 AppleScript 代码中加入大量垃圾变量与算术填充以对抗静态阅读。
  4. 重复感染可形成持久化叠加：WithSecure 在 10 月 27 日的感染案例中观察到新旧两个 LaunchAgent 并存运行，旧控制服务器仍在持续下发任务超过 20 分钟。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：EtherHiding 链上寻址与 1–8 分钟 / 22 小时延迟假系统密码框诱骗

* **行为序列与强迫交互**：
  1. 内存中的加载器通过向 4 个公共 Polygon RPC 端点依次发起 `eth_call` JSON-RPC 请求（每个端点超时上限 15 秒），调用智能合约的 `getServerURL()` 函数（函数选择器 `0x2686ecea`）获取最新 C2 域名（2026 年 6 月 14 日至 10 月 22 日均查询同一合约，10 月 27 日版本切换至第二个合约；6 月至 10 月累计轮换 14 个指令域名）。
  2. 后门先拉取 `bmodule` 模块并进入任务轮询；为获取用户登录口令，后门在屏幕前台弹出仿冒「系统偏好设置」（System Preferences）的密码输入对话框。
  3. 每次输入均被送往 `dscl . authonly` 进行系统级校验（首先尝试空密码）；一旦验证通过，恶意程序将明文登录密码写入用户主目录隐藏文件 `.passphrase`，并将构建 ID 写入 `.txid`。
  4. **分波次延迟社工时序**：WithSecure 时序遥测显示，首轮密码捕获集中发生在脚本执行后不到 1 分钟至约 8 分钟之间；若需补充或再次捕获，后门会在感染约 **22 小时**后及后续数天重新触发延迟密码验证弹窗，从而在时间上与最初的网页粘贴操作彻底脱钩，降低用户戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（仿冒系统偏好设置弹窗）】**
> * 后门在前端弹出仿冒 macOS「System Preferences」（系统偏好设置）样式的密码认证对话框，分别在感染后 1–8 分钟内及延迟约 22 小时后诱骗受害者输入本机登录密码。

#### 阶段 4：多维凭据收割、Finder 绕过容器取 Cookie 与外传/挖矿变现

* **行为序列与强迫交互**：
  1. 在获得凭据与任务指令后，控制端按需下发 `smodule`（全量窃密）、`lmodule`（轻量窃密）、`init`（10 月 20 日起用于上报构建 ID、硬件 UUID、用户名及已安装应用清单以辅助筛选任务）、`ledger` 与 `shell` 等模块。
  2. 窃密模块广泛收割核心资产：
     * 调用 `security find-generic-password` 读取 Chrome、Edge、Brave、Opera 与 Vivaldi 的 Safe Storage 密钥，并采集各浏览器配置文件中的 `Cookies`、`History`、`Login Data` 与 `Web Data`；
     * 读取 LastPass 与 NordPass 密码管理器扩展的 IndexedDB 存储数据；
     * 直接窃取登录钥匙串文件 `login.keychain-db`；
     * 针对受沙盒容器保护的 Safari Cookie，利用 AppleScript 指挥 `Finder` 将 `Cookies.binarycookies` 复制到临时目录，借此规避直接读取受保护容器的权限拦截；
     * 探测桌面端加密货币钱包目录（报告暂未确认钱包文件内容是否被成功外传），并通过 `system_profiler` 与公网 IP 查询收集主机画像；此外还会执行 `tccutil reset All`（具体意图尚不明确）。
  3. 窃取数据由 `ditto` 在 `/tmp` 目录下打包为长十六进制命名的 `.zip` 压缩包，通过带 90 秒超时的 multipart `curl POST`（附带 `txid` 表单字段）经 HTTPS 上传至 C2 的 `upload.php` 接口，并同步向另一台独立服务器发起明文 HTTP 二次上传。
  4. `ledger` 与 `shell` 任务还会直接从 GitHub 官方 Releases 下载适用于 macOS arm64 的 `XMRig v6.26.0` 挖矿程序，移除其下载隔离属性（quarantine attribute），将工作目录改名为 `rigupdater` 或 `applecomlistupdate` 伪装成苹果组件，以 13 线程连接两个矿池持续挖矿。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **关键系统调用与进程行为链特征**：
  * **无磁盘脚本的 LaunchAgent `.plist`**：持久化项驻留于用户 `LaunchAgents` 目录，标签匹配 `com[a-z]{16}`（早期）或 `com\.Apple[a-z]{16}`（2026 年 10 月后），`KeepAlive` 为 `true`（早期含 `RunAtLoad`），`ProgramArguments` 调用 `/bin/bash` 解码 Base64 并直接管道输入 `osascript`。
  * **Terminal → Shell → `osascript` → `dscl` / `security` / `Finder` / `ditto` / `curl` 进程树**：短时间内由 Terminal 衍生联网脚本并写入 `LaunchAgents`；`osascript` 进程树内出现向 Polygon RPC 发起 `eth_call`（选择器 `0x2686ecea`）、调用 `dscl . authonly`（注意：密码作为命令行参数传递，可被开启命令行审计的进程日志明文记录）、执行 `security find-generic-password` 读取浏览器 Safe Storage、执行 `tccutil reset All`、调用 `Finder` 搬运 `Cookies.binarycookies`、在 `/tmp` 下以 `ditto` 生成十六进制命名 `.zip` 并以 `curl POST`（携带 `txid` 字段）上传至 `upload.php`。
  * **本地隐藏工件与伪装挖矿目录**：用户主目录下 `.passphrase`（明文密码）与 `.txid`（构建 ID）；伪装工作目录 `rigupdater` / `applecomlistupdate`（剥离隔离属性后运行 arm64 `XMRig 6.26.0`）。
  * **MITRE ATT&CK 映射**：`T1204.004`（User Execution: Malicious Copy and Paste / ClickFix）、`T1102.001`（Web Service: Dead Drop Resolver — Polygon 智能合约寻址）、Credentials from Password Stores。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Phexia macOS Stealer: ClickFix Chain Explained - Brandefense](https://brandefense.io/security-news/phexia-macos-clickfix-stealer-launchagent-polygon)
