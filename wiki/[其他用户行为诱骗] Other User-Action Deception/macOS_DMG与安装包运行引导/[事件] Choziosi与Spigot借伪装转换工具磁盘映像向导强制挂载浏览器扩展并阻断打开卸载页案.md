# [事件] Choziosi与Spigot借伪装转换工具磁盘映像向导强制挂载浏览器扩展并阻断打开卸载页案

* **攻击类型**：跨平台恶意广告软件与浏览器劫持器（Browser Hijacker / Malvertiser）/ 磁盘映像（ISO / DMG）伪装诱导执行脚本 + 强制加载恶意浏览器扩展并劫持搜索流量
* **活跃时间与地区**：2022 年 1 月至 2022 年 5 月（G-Data 于 2022 年 1 月披露“Choziosi Loader”；Red Canary 于 2022 年 2 月末监测到部分 macOS 变种活动，Colin Cowie 于 2022 年 4 月末发表 macOS 变种分析，Red Canary 于 2022-05-25 发布完整跨平台分析；Malwarebytes 长期追踪并命名 `Adware.Spigot`） · 全球（覆盖 Windows 与 macOS 双平台；原文未披露具体感染数量与涉案金额）。
* **涉事软件与样本**：
  * **恶意家族**：`ChromeLoader`（G-Data 命名为 `Choziosi Loader`）及同类浏览器劫持家族 `Adware.Spigot`（关联威胁名 `PUP.Optional.Spigot`）。
  * **伪装载体与投放组件**：
    * Windows 端：伪装为盗版影视或破解电子游戏的 `.ISO` 磁盘映像（含安装可执行文件 `CS_Installer.exe` 与 Windows 任务计划程序 `.NET` 封装器），以及包含恶意 Chrome 扩展的远程归档文件；
    * macOS 端：伪装免费资源下载的 `.DMG` 苹果磁盘映像（内含安装脚本、下载至 `/private/var/tmp/` 的恶意浏览器扩展 ZIP 包及 `/Library/LaunchAgents` 下的 `.plist` 持久化文件）；
    * `Adware.Spigot`：常以特定主题的实用额外搜索扩展（例如文件格式转换器 `file converters`）名义借误导性广告诱导用户自行安装。
  * **样本哈希（Red Canary 图 2 VirusTotal ISO 样本 SHA-256）**：`fa52844b5b7fcc0192d0822d0099ea52ed1497134a45a2f06670751ef5b33cd3`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社交平台二维码、破解资源与格式转换广告引流

* **行为序列与强迫交互**：
  1. 在 `ChromeLoader`（`Choziosi Loader`）活动中，攻击者通过付费安装站点（pay-per-install sites）及 Twitter 等社交媒体帖子投放诱饵，帖子内附带可扫描二维码（QR code）或诱导链接，伪装成破解电子游戏、盗版电影、电视剧或 BT 种子资源，将用户引流至恶意下载站。
  2. 在 `Adware.Spigot` 活动中，攻击者则通过激进且具误导性的广告，将浏览器扩展包装为特定领域的实用附加搜索工具（如文件转换器 `file converters`），诱导用户主动触发下载安装。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意帖子与广告以破解游戏、盗版影视种子（"posing as a cracked video game or pirated movie or TV show"）或文件转换器等实用搜索附加扩展（"promoted as useful additional search extensions for a specific subject (e.g., file converters)"）为幌子吸引用户下载。

#### 阶段 2：挂载伪装 ISO / DMG 磁盘映像并诱导运行安装脚本

* **行为序列与强迫交互**：
  1. **Windows 路径**：受害者下载并执行 `.ISO` 文件后，系统将其解压并挂载为虚拟驱动器，内含安装程序 `CS_Installer.exe` 及一个 Windows 任务计划程序的 `.NET` 封装器。
  2. **macOS 路径**：受害者下载并打开苹果磁盘映像 `.DMG` 文件，映像内并未包含常规可执行文件，而是嵌入了一个针对 Chrome 或 Safari 浏览器的安装引导脚本，诱导终端用户运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 3：隐蔽持久化与强制加载恶意浏览器扩展

* **行为序列与强迫交互**：
  1. **Windows 路径**：运行 `CS_Installer.exe` 后，进程并不直接调用 `schtasks.exe`，而是加载 Task Scheduler COM API 并向 `svchost.exe` 发起跨进程注入，创建一个名为 `"ChromeLoader"` 的计划任务；该任务经 `svchost.exe` 拉起 `cmd.exe` 执行带缩短参数 `-encodedcommand` 的 Base64 编码 PowerShell 命令。解码脚本检查目标路径是否存在 ChromeLoader 扩展，若未找到则通过 `wget` 从远端拉取扩展压缩包解压至 `AppData\Local`，随即调用 `Unregister-ScheduledTask` 静默删除计划任务，最终由 PowerShell 启动 `chrome.exe` 并附加 `--load-extension` 命令行参数指向下载目录强制加载恶意扩展。
  2. **macOS 路径**：用户执行安装脚本后，脚本将 Base64 编码命令从 `sh` 重定向至 `bash` 执行，调用 `cURL` 下载包含恶意扩展的 ZIP 包并解压至 `/private/var/tmp/`，利用 `grep` 检索 `Google Chrome` 进程，进而带命令行扩展加载参数重启 Chrome（并支持向 Safari 加载扩展）；同时向 `/Library/LaunchAgents` 追加 `.plist` 配置文件，确保每次用户登录图形界面时持续运行该 Bash 脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

#### 阶段 4：篡改主页与搜索流量并阻断打开扩展卸载页

* **行为序列与强迫交互**：
  1. 恶意扩展成功挂载至 Chrome 或 Safari 后，立即篡改浏览器新标签页与默认搜索引擎设置（`Adware.Spigot` 亦表现出相同症状），全面劫持用户搜索查询并将流量持续重定向至恶意广告推广站点。
  2. 当受害者察觉异常并尝试打开 Chrome 扩展管理页面卸载该扩展时，恶意扩展会强制将页面重定向跳离扩展管理页，阻止用户完成移除操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **Windows 端跨进程注入与编码 PowerShell 特征（Red Canary 分析）**：
  * **虚拟磁盘跨进程注入**：位于挂载 ISO 虚拟驱动器中的 `CS_Installer.exe` 通过 Task Scheduler COM API 跨进程注入位于 `C:\` 盘的系统进程 `svchost.exe` 以创建名为 `"ChromeLoader"` 的计划任务，绕过对 `schtasks.exe` 的常规命令行监控。
  * **缩短参数与自清理逻辑**：计划任务经 `cmd.exe` 启动 PowerShell 并使用缩短版编码参数（`-e` / `-en` / `-enc` 直至 `-encodedcommand`），脚本内部包含多个 `$` 变量声明；利用 `wget` 下载扩展归档后调用 `Unregister-ScheduledTask` 抹除计划任务痕迹，再以 `powershell.exe` 为父进程拉起 `chrome.exe --load-extension=<AppData\Local路径>`。
* **macOS 端管道解码与 LaunchAgents 持久化特征（Red Canary 分析）**：
  * **Shell 编码管道**：命令行通过 `echo` 与 `base64` 将编码载荷重定向至 `sh`、`bash` 或 `zsh`（Red Canary 检测规则重点监测 `parent_process_equals_any (sh || bash)` 且命令行包含 `/tmp/`、`load-extension` 或 `chrome`）。
  * **载荷落盘与驻留**：扩展 ZIP 经 `cURL` 下载并解压于 `/private/var/tmp/`，同时在 `/Library/LaunchAgents` 目录写入 `.plist` 实现图形会话登录自启。
* **样本 SHA-256 哈希**：
  * `fa52844b5b7fcc0192d0822d0099ea52ed1497134a45a2f06670751ef5b33cd3`（Red Canary 披露之恶意 ISO 样本 VirusTotal 记录）

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ChromeLoader: a pushy malvertiser](https://redcanary.com/blog/threat-detection/chromeloader)
  * [Adware.Spigot Malwarebytes Threat Analysis](https://www.malwarebytes.com/blog/detections/adware-spigot)
