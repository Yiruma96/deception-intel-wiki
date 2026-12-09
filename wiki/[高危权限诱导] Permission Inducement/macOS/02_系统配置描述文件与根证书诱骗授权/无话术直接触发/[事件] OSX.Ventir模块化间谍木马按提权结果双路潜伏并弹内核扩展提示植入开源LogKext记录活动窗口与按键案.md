# [事件] OSX.Ventir模块化间谍木马按提权结果双路潜伏并弹内核扩展提示植入开源LogKext记录活动窗口与按键案

* **攻击类型**：高危权限诱导 · 盗版软件潜在载体投放、提权双路潜伏与内核扩展安装弹窗交互
* **活跃时间与地区**：2014 年 10 月由卡巴斯基与 Intego 相继披露 · 全球范围（Intego 推测可能通过 BitTorrent 等 P2P 盗版软件站点传播；卡巴斯基提及与 Yandex、Mail.ru 及 Gmail 登录凭据泄露事件背景高度相关） · 定量指标：原文未披露具体感染规模或涉案金额
* **涉事软件与样本**：传播载体推测：P2P 盗版软件木马程序（64 位 Mach-O 投放器）；恶意家族与检出名：卡巴斯基检出为 `Trojan-Dropper.OSX.Ventir.a`、`Backdoor.OSX.Ventir.a`、`Trojan-Spy.OSX.Ventir.a`、`not-a-virus:Monitor.OSX.LogKext.c`，Intego VirusBarrier 检出为 `OSX/Ventir`、`OSX/logKext.E`（`Keymap.plist`）与 `OSX/logKext.D`（`updated.kext`）；开源滥用组件：GitHub 开源 `LogKext`（包含 `updated.kext`、`Keymap.plist`、`EventMonitor`）；持久化配置：`com.updated.launchagent.plist`；C2 服务器：`http://220.175.13.250:82/macsql.php?mode=getcmd&key=1000&udid=000C29174BA0`；样本哈希（MD5）：`9283c61f8cce4258c8111aaf098d21ee`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与下载运行投放器

* **行为序列与强迫交互**：
  1. Intego 指出 Ventir 属于木马程序（Trojan horse），推测受害者很可能是在从 BitTorrent 等点对点（P2P）网站下载盗版软件时意外获取并运行了该投放器。
  2. 该 64 位 Mach-O 投放器（MD5: `9283c61f8cce4258c8111aaf098d21ee`）将后续全部恶意组件以二进制形式隐藏在自身 `__data` 数据段内。
* **真实诱骗原话 / 界面文案**：原文未披露盗版下载页的具体诱骗文案。

![阶段 1 实景（报告原图）：IDA Pro 中显示的 Ventir 投放器 __data 数据段与内嵌模块符号](../../../../assets/report_screenshots/p1_perm/securelist-com-175ed78b4f_21dc2bcf.png)

#### 阶段 2：检测提权状态并执行双路目录潜伏

* **行为序列与强迫交互**：
  1. 投放器启动后立刻调用 `geteuid()` 检测自身是否持有 `root` 管理员权限，进而决定系统级或用户级双路潜伏目录（利用以 `.` 开头的 `.local` 隐藏文件夹在 Finder 默认设置下对用户不可见）：
     * **若拥有 `root` 权限**：将文件写入 `/Library/.local` 与 `/Library/LaunchDaemons`（Intego 亦写作 `/Library/LaunchDaemon/`）。
     * **若未获得 `root` 权限**：将文件写入 `~/Library/.local` 与 `~/Library/LaunchAgents`。
  2. 投放器向上述隐藏目录写入 `updated`（进程监控拉起）、`reweb`（互保拉起）、`update`（后门模块）、`libweb.db`（存储 C2 地址等配置）及 `com.updated.launchagent.plist` 自启属性列表，并通过 `launchctl load %s/com.updated.launchagent.plist` 注册开机自启。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外文案。

#### 阶段 3：触发内核扩展安装弹窗并双模部署按键监控

* **行为序列与强迫交互**：
  1. **高权限路径（有 `root`）**：投放器释放 `/Library/.local/kext.tar`，从中解压出开源 `LogKext` 的三件套：`updated.kext`（内核级击键拦截驱动，安装至 `/System/Library/Extensions/updated.kext`）、`Keymap.plist`（键码字符映射表，安装至 `/Library/.local`）以及 `EventMonitor`（日志代理，安装至 `/Library/.local`）。
  2. **端侧弹窗提示**：Intego 明确指出，当木马在 `root` 权限下向 `/System/Library/Extensions/` 安装 `updated.kext` 并部署 `Keymap.plist` 与 `EventMonitor` 时，用户端极有可能看到系统弹窗提示（"There is a good chance the user will see a popup for this when it's installed" / "users may see a popup when it's installed"）；一旦用户放行或未加留意，投放器随即执行 `kextload /System/Library/Extensions/updated.kext` 将键盘拦截驱动载入内核。
  3. **低权限路径（无 `root`）**：投放器不安装内核驱动，而是将用户态 `EventMonitor` 释放到 `~/Library/.local/EventMonitor`，依托 Carbon Event Manager API 挂钩系统键盘事件。
  4. 部署完毕后，投放器拉起 `reweb` 并将自身删除。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 当拥有 `root` 权限的投放器安装 `/System/Library/Extensions/updated.kext`、`Keymap.plist` 及 `EventMonitor` 组件时，受影响 Mac 端会触发相关安装提示弹窗（Intego 原文描述为“There is a good chance the user will see a popup for this when it’s installed”与“users may see a popup when it’s installed”）。

#### 阶段 4：互保对抗、记录活动窗口与按键及远控收割

* **行为序列与强迫交互**：
  1. `updated`（执行 `killall -9 reweb` 后持续轮询 `EventMonitor` 和 `update` 进程）与 `reweb`（清理并重启 `updated`）互相守护，防止用户手动查杀。
  2. `EventMonitor` 在每次击键前调用 `GetFrontProcess` 与 `CopyProcessName` 捕获当前焦点窗口所属应用名称（记录格式 `[Application {process_name} is the frontwindow]`），并将修饰键（`[command]`、`[option]`、`[ctrl]`、`[fn]`、`[ESC]`、`[tab]`、`[backspace]` 等）与按键字符完整写入隐藏日志 `Library/.local/.logfile`（卡巴斯基实测截获了受害者在 `yandex.ru` 登录邮箱的用户名与密码）。
  3. `update` 后门模块循环向 `http://220.175.13.250:82/macsql.php?mode=getcmd&key=1000&udid=000C29174BA0` 发起 HTTP GET 请求，接受攻击者下发的配置修改、Shell 命令执行、文件回传（可将 `.logfile` 传出）及组件更新指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：IDA Pro 中显示的 Backdoor.OSX.Ventir.a 远控指令分发控制流图](../../../../assets/report_screenshots/p1_perm/securelist-com-175ed78b4f_4ff06c62.png)

---

### 真实样本静态逆向与代码对抗特征

* **隐藏目录与自启清单**：
  * 核心隐藏目录：`/Library/.local`（root）或 `~/Library/.local`（普通用户），在 Finder 默认配置下不可见（排查需开启 `defaults write com.apple.finder AppleShowAllFiles TRUE` 并 `killall Finder`）。
  * `launchd` 驻留文件：`com.updated.launchagent.plist`（位于 `/Library/LaunchDaemons/` 或 `~/Library/LaunchAgents/`），指向 `Library/.local/updated`；加载命令为 `launchctl load %s/com.updated.launchagent.plist`。
* **内核扩展与按键映射（开源 `LogKext` 复用）**：
  * 解压源：`/Library/.local/kext.tar`，释放 `/System/Library/Extensions/updated.kext`（通过 `kextload /System/Library/Extensions/updated.kext` 载入）、`Keymap.plist` 与 `EventMonitor`。
  * 用户态替代方案：通过 Carbon API（`GetFrontProcess`、`CopyProcessName` 及 Carbon Event Manager API）监听全局按键与前台进程名，日志输出至 `Library/.local/.logfile`。
* **C2 通信与后门命令**：
  * 轮询 URL：`http://220.175.13.250:82/macsql.php?mode=getcmd&key=1000&udid=000C29174BA0`
  * 支持指令：`reboot`、`restart`、`uninstall`、`show config`、`down exec`、`down config`、`upload config`、`update config:[parameters]`、`executeCMD:[parameter]`（`popen(cmd, "r")`）、`executeSYS:[parameter]`（`system(cmd)`）、`executePATH:[parameter]`、`uploadfrompath:[parameter]`、`downfile:[parameters]`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Ventir Trojan: Assemble Your MacOS Modular Spy & LogKext Keylogger - Kaspersky Securelist](https://securelist.com/the-ventir-trojan-assemble-your-macos-spy/67267)
  * [Ventir Trojan Intercepts Keystrokes and Active Window Titles on Mac - Intego](https://www.intego.com/mac-security-blog/ventir-trojan-intercepts-keystrokes-from-mac-os-x-computers)
