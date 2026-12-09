# [事件] OSX.OpinionSpy捆绑数十款免费Mac屏幕保护程序诱导安装输入管理员密码以root驻留注入浏览器案

* **攻击类型**：高危权限诱导 · 免费实用软件/屏保捆绑 + 误导性“市场调研”条款掩护 + 管理员密码提权驻留与浏览器内存注入窃密
* **活跃时间与地区**：2008 年（Windows 版本已存在）至 2010 年 6 月（Intego 于 2010-06-01 发布高危安全警报，VirusBarrier X6 自 2010-05-31 特征库起支持查杀；The Guardian 于 2010-06-02 报道） · 全球范围 Mac OS X 用户（主要通过第三方免费下载站及莫斯科开发者 Alex Korsakoff 注册的 `7art-screensavers.com` 及其合作站分发；已确认至少涉及 29 款免费时钟/风景屏幕保护程序与 1 款音频转换应用）
* **涉事软件与样本**：
  * **恶意家族**：`OSX/OpinionSpy`（又称 `PremierOpinion`，由 VoiceFive Networks / comScore 关联实体运营）
  * **分发平台**：`MacUpdate`、`VersionTracker`、`Softpedia`、`7art-screensavers.com` 及其合作伙伴站点、部分开发者官网
  * **已确认捆绑的 29 款免费屏幕保护程序（`7art-screensavers`）**：
    * `7art Eternal Love Clock ScreenSaver v.2.8`、`7art Foliage Clock ScreenSaver v.2.8`、`Color Therapy Clock ScreenSaver v.2.8`、`Crystal Clock ScreenSaver v.2.6`、`Emerald Clock ScreenSaver v.2.8`、`Everlasting Flowering Clock ScreenSaver v.2.8`、`Fiesta Clock ScreenSaver v.2.8`、`Fire Element Clock ScreenSaver v.2.8`、`Fractal Sun Clock ScreenSaver v.2.8`、`Freezelight Clock ScreenSaver v.2.9`、`Full Moon Clock ScreenSaver v.2.8`、`Galaxy Rhythm Clock ScreenSaver v.2.8`、`Gravity Free Clock ScreenSaver v.2.8`、`Lighthouse Clock ScreenSaver v.2.8`、`Love Dance Clock ScreenSaver v.2.8`、`Magic Forest Clock ScreenSaver v.2.8`、`Nature Harmony Clock ScreenSaver v.2.8`、`One World Clock ScreenSaver v.2.8`、`Precious Stone Clock ScreenSaver v.2.8`、`Radiating Clock ScreenSaver v.2.8`、`Rocket Clock ScreenSaver v.2.8`、`Secret Land ScreenSaver v.2.8`、`Serenity Clock ScreenSaver v.2.8`、`Silver Snow Clock ScreenSaver v.2.8`、`Sky Flight Clock ScreenSaver v.2.8`、`Sky Watch ScreenSaver v.2.8`、`Sunny Bubbles Clock ScreenSaver v.2.9`、`Water Color Clock ScreenSaver v.2.8`、`Water Element Clock ScreenSaver v.2.8`
  * **已确认捆绑的免费应用程序（1 款）**：`MishInc FLV To Mp3`（`http://www.mishinc.info/mac_flv_to_mp3.php`）
  * **驻留与通信端口**：系统级 `launchd` 服务（以 `root` 身份无界面运行）；开启 TCP 8254 端口 HTTP 后门，并通过 80、443 端口加密上传数据

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：热门下载站与免费屏幕保护程序引流

* **行为序列与强迫交互**：
  1. 受害者在 `MacUpdate`、`VersionTracker`、`Softpedia` 等第三方软件下载站、`7art-screensavers.com` 及其合作站，或部分开发者官网下载看似无害的免费精美屏幕保护程序（如各类 7art 时钟屏保）或音视频转换工具（`MishInc FLV To Mp3`）。
  2. 为规避静态安装包查杀，初始下载的应用程序或屏保安装包本身并不直接内置 `OSX/OpinionSpy` 恶意程序，而是在用户后续运行安装向导时才临时联网拉取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 2：以“市场调研”条款掩护并联网下载间谍主体

* **行为序列与强迫交互**：
  1. 部分捆绑软件在安装信息中附带冗长、隐晦且具误导性的条款，要求用户点击同意同时安装一款所谓的“市场调研（market research）”程序，宣称其仅用于收集浏览与购物信息以制作市场报告；另一部分未作提示或直接从开发者网站分发的软件甚至完全不告知该附加组件的存在。
  2. 用户点击同意继续安装后，安装向导在后台静默下载 `OSX/OpinionSpy` 间谍组件，且在官方 FAQ 中未提供任何卸载 Mac 版 PremierOpinion 的说明或选项。
* **真实诱骗原话 / 界面文案**：

> **【原文核心条款关键字】**
> * `"market research"`（市场调研）
>
> **【原文转述话术】**
> * 部分应用附带的说明文档中夹带了一段需要用户接受的误导性文本，声称将随软件一并安装一款“市场调研（market research）”程序，仅收集用户的网页浏览与消费购买信息用于市场报告；另有部分同类程序甚至未给出任何此类提示。

#### 阶段 3：安装向导骗取管理员密码以 `root` 权限脱离宿主持久化驻留

* **行为序列与强迫交互**：
  1. 安装过程中，系统弹出管理员认证框请求用户输入本机管理员密码。由于受害者正在安装免费屏保或工具，往往习惯性输入密码放行安装。
  2. 取得管理员授权后，`OSX/OpinionSpy` 以 `root` 最高权限安装为一个无任何可视化界面（headless）的后台服务，并注册到系统级 `launchd` 服务管理中；一旦进程因任何原因终止，`launchd` 会立即自动重新拉起。
  3. 即使受害者事后觉得不对劲而删除当初安装的屏幕保护程序或免费应用，`OSX/OpinionSpy` 依然独立留存在系统中继续以 `root` 权限运行。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 免费屏幕保护程序与配套安装器在安装流程中弹出管理员密码输入框，诱导用户输入本机管理员凭据授予 `root` 级访问与修改权限（报告未收录该密码弹窗的具体文字原文）。

#### 阶段 4：全盘及局域网扫描、浏览器内存注入与调研弹窗收割

* **行为序列与强迫交互**：
  1. **开启本地 HTTP 后门**：监听并开放 TCP 8254 端口作为 HTTP 后门入口。
  2. **全盘与共享卷扫描**：占用大量 CPU 资源扫描本机及所有可访问的网络共享卷文件，在企业或校园内网环境下可能使大量机密文件面临泄露风险。
  3. **局域网流量嗅探**：监控并分析进出受感染 Mac 的本地网络数据包，借单台受感染主机收集同网段内其他计算机收发的数据。
  4. **浏览器内存注入窃密**：在不修改硬盘上的原始程序文件、且无需用户任何交互的情况下，直接在内存中向运行态的 `Safari`、`Firefox` 与 `iChat` 注入恶意代码，窃取个人数据。
  5. **加密外传与弹窗诱导填表**：定期通过 80 和 443 端口向多个远程服务器加密回传扫描文件清单、电子邮件地址、`iChat` 消息头、访问 URL、用户名、密码、信用卡号、浏览器书签与历史记录等；同时支持无感自动静默升级新功能，偶尔还会弹出对话框直接要求用户输入姓名或填写调查问卷；部分受害 Mac 在运行一段时间后会出现系统异常卡死、必须强制重启的故障。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 间谍程序在驻留期间偶尔主动弹出对话框，诱导受害者填报姓名等个人信息或填写各类调查问卷（报告未收录该问卷弹窗的逐字原文）。

---

### 真实样本静态逆向与代码对抗特征

* **宿主与下载解耦机制**：恶意载荷不打包在初始 `.dmg`/安装文件内，而是在运行安装向导期间联网下载，以规避缺乏实时防护的静态查杀。
* **无磁盘痕迹的内存注入（Code Injection）**：
  * 对 `Safari`、`Firefox`、`iChat` 采用纯内存动态注入技术，不改写 `/Applications` 下对应应用的磁盘二进制文件，借此躲避常规文件完整性检查。
* **系统级持久化与后门端口**：
  * 注册系统级 `launchd` 守护服务并拥有 `root` 权限，具备自愈保活能力；删除原始 `7art` 屏保或 `MishInc FLV To Mp3` 不会触发任何联动卸载。
  * 开放 `TCP 8254` 端口 HTTP 后门；外联加密回传走 `TCP 80` 与 `TCP 443` 端口。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Intego Security Alert: OSX/OpinionSpy Spyware Installed by Freely Distributed Mac Screensavers](https://www.intego.com/mac-security-blog/intego-security-alert-osxopinionspy-spyware-installed-by-freely-distributed-mac-applications)
  * [Mac Spyware Piggybacking on Free Screensavers Requests Root Password and Injects into Safari](https://www.theguardian.com/technology/blog/2010/jun/02/apple-spyware-intego-discovery)
