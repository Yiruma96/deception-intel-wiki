# [事件] OSX.Siggen克隆WhatsApp桌面版下载站投递Platypus封装应用捆绑包冒用Dropbox标识驻留案

* **攻击类型**：高危权限诱导 / 仿冒即时通讯软件下载站与伪造可信 Bundle ID 静默驻留（macOS 后门木马）
* **活跃时间与地区**：2019 年 4 月（收录于 SentinelOne 于 2019 年 7 月发布的 H1 macOS 恶意软件综述） · 全球无差别针对 macOS 用户 · 具体感染量与涉案金额原文未披露
* **涉事软件与样本**：恶意家族 `OSX.Siggen`（亦关联 `Mac.BackDoor.Siggen`）；仿冒下载域名 `message-whatsapp.com`；投递伪装应用包 `WhatsAppService.app`（由开源工具 `Platypus` 封装）；伪造 `Info.plist` Bundle ID `inc.dropbox.com`；持久化 LaunchAgent 标签 `com.enzo`；内部脚本 `c.sh` 与 `/Users/Shared` 落盘载荷；底层远控套件 `Evil.OSX`；样本 SHA-256：`437a6eb61be177eb6c6652049f41d0bc4460b6743bc9222db95b947bfe68f08f`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搭建高仿 WhatsApp 下载站实施路过式下载投毒

* **行为序列与强迫交互**：
  1. 2019 年 4 月，攻击者注册高仿域名 `message-whatsapp.com`，搭建对外宣称同时提供手机版与电脑版 WhatsApp 客户端的欺诈下载网站。
  2. 当使用 macOS 的访客访问该网站时，页面通过路过式下载（drive-by-download）方式向受害者 Mac 下发一个名为 `WhatsAppService.app` 的恶意应用程序捆绑包，诱导用户将其当作 WhatsApp 桌面版程序打开使用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（仿冒官网宣称）】**
> * 欺诈网站 `message-whatsapp.com` 声称为手机和桌面电脑用户提供 WhatsApp 客户端下载。

#### 阶段 2：借助 Platypus 封装与伪造 Dropbox 身份及隐藏 Dock 图标静默运行

* **行为序列与强迫交互**：
  1. 受害者在本地打开 `WhatsAppService.app` 后，由于该应用是使用开发者工具 `Platypus`（专门用于将命令行脚本打包为 macOS `.app` 捆绑包的工具）构建的，且其 `Info.plist` 中将 `LSUIElement` 键值设为 `TRUE`，程序在后台运行时不会在 macOS Dock 栏显示任何图标，从而向受害者完全隐蔽自身运行状态。
  2. 同时，应用包内 `Info.plist` 蓄意冒用了合法云盘厂商的 Bundle Identifier——`inc.dropbox.com`，并声明兼容自 2012 年发布的 macOS 10.8 Mountain Lion 起的所有系统版本，以迷惑终端用户与基础安全审计。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：解码释放 LaunchAgent 驻留并部署 Evil.OSX 后门套件接管主机

* **行为序列与强迫交互**：
  1. `WhatsAppService.app` 启动后执行其 `Resources` 目录下的纯文本 ASCII 文件，内含经过轻度混淆与 Base64 编码的 Shell 脚本（包括 `c.sh`）。
  2. 脚本通过 `cURL` 下载并安装名为 `com.enzo` 的 `LaunchAgent` 实现开机持久化驻留，同时向 `/Users/Shared` 目录释放二阶段载荷。
  3. 进一步解码执行后，该 Base64 Shell 脚本会还原出一段通过 `exec` 运行的 Python 代码，调用公开的后渗透利用套件 `Evil.OSX` 在受感染 Mac 上植入远控后门，使攻击者能够完全控制受害设备甚至将其纳入僵尸网络（botnet）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Platypus 封装与 `Info.plist` 伪装参数**：
  * 样本利用 `Platypus` 将命令行脚本打包为 `WhatsAppService.app`，无须编写原生 GUI；
  * `CFBundleIdentifier` 伪造为 `inc.dropbox.com`；
  * 最低系统要求设置为 macOS `10.8`（Mountain Lion）及以上以最大化覆盖存量主机；
  * 设置 `LSUIElement = TRUE` 隐藏运行时的 Dock 图标（正常情况下仅用于顶部状态栏驻留应用，此处被滥用以隐藏恶意进程）。
* **Base64 混淆脚本与载荷释放特征**：
  * `Resources` 目录包含轻度混淆的 Base64 编码 Shell 脚本（含 `c.sh`），通过 `echo <base64> | base64 --decode` 解码后直接转为 Python 脚本并调用 `exec` 执行；
  * 通过 `cURL` 拉取持久化代理 `com.enzo`（LaunchAgent），并将恶意载荷释放至 `/Users/Shared`；
  * 最终调用公开后渗透工具包 `Evil.OSX` 建立远控后门通道。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [10 macOS Malware Outbreaks: OSX.Siggen Fake WhatsApp Trojan](https://www.sentinelone.com/blog/macos-malware-2019-first-six-months)
  * [Mac.BackDoor.Siggen & Indicators of compromise (Dr.Web)](https://vms.drweb-av.pl/virus/?i=17786545&lng=pl)
  * [VirusTotal 样本记录 (437a6eb61be177eb6c6652049f41d0bc4460b6743bc9222db95b947bfe68f08f)](https://www.virustotal.com/gui/file/437a6eb61be177eb6c6652049f41d0bc4460b6743bc9222db95b947bfe68f08f/detection)
