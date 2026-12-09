# [APT] Lazarus Famous Chollima 假视频面试报错弹窗诱装 VCam 后门案

* **攻击类型**：高危权限诱导 · 假在线视频面试设备故障报错诱骗与伪造 Gatekeeper 损坏弹窗掩护投递（`Contagious Interview` / macOS `Ferret` & `FlexibleFerret` 家族）
* **活跃时间与地区**：2023 年 11 月起（`Contagious Interview` 行动持续至今）、2024 年 12 月下旬（扩展至 GitHub Issue 钓鱼投递）、2025 年 1 月底（苹果发布 XProtect 5286 规则拦截部分早期变种）至 2025 年 2 月 3 日（SentinelLABS 披露尚未被 XProtect 检测的 `FlexibleFerret` 新变种） · 面向全球求职开发者及 GitHub 开源开发者
* **涉事软件与样本**：
  * **攻击组织**：朝鲜关联威胁组织（`Contagious Interview` / Lazarus / Famous Chollima，技术指标与 `Hidden Risk` 行动重叠）
  * **伪装软件与安装包**：`VCam`（`VCam_ARM64.zip` SHA-1：`203f7cfbf22b30408591e6148f5978350676268b`、`VCam_x86_64.zip` SHA-1：`aa172bdccb8c14f53c059c8433c539049b6c2cdd`）、`CameraAccess`（`CameraAccess.zip` SHA-1：`a25dff88aeeaaf9f956446151a9d786495e2c546`）、`versus.pkg`（SHA-1：`388ac48764927fa353328104d5a32ad825af51ce`，内含 `InstallerAlert.app`、`versus.app` 及二进制 `zoom`）、`ffmpeg.sh`、`ChromeUpdate`
  * **关键组件哈希（SHA-1）**：`InstallerAlert`（`1a28013e4343fddf13e5c721f91970e942073b88` 等 7 枚变体）、`Mac-Installer.AlertMsg`（`b071fbd9c42ff660e3f240e1921533e40f0067eb`）、`zoom`（`ee7a557347a10f74696dc19512ccc5fcfca77bc5`）；另有苹果 XProtect 封堵的 `FROSTYFERRET_UI`（6 枚）及 `FRIENDLYFERRET_SECD`（4 枚，`com.apple.secd` 伪装）
  * **Bundle ID 与签名证书**：Bundle ID `Mac-Installer.InstallerAlert`、`Mac-Installer.AlertMsg`；签名主体 `Liseth Alejandra Trujillo Garcia`（Team ID：`58CD8AD5Z4`，Dev ID：`VFYPGAKSLY`，后被苹果吊销）
  * **C2 与外传通道**：`zoom.callservice[.]us`（仿冒 Zoom 域名）、`api.ipify.org`（公网 IP 解析）、Dropbox API（`api.dropboxapi.com/oauth2/token`、`content.dropboxapi.com/2/files/upload`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假招聘官面试邀约与 GitHub 开源仓库 Issue 广谱诱捕

* **行为序列与强迫交互**：
  1. 攻击者伪装成技术招聘官联系求职开发者，发送虚假在线视频面试网页链接；该行动至少自 2023 年 11 月起持续活跃。
  2. 2024 年 12 月下旬起，攻击者进一步将投放面从定向求职者扩展至开源社区，直接在合法开发者的 GitHub 仓库下创建虚假 Issue 或发表评论，附上指向 `ffmpeg.sh` 及 `Ferret` 家族安装包的引导指令。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * SentinelLABS 报告指出，假招聘官要求应聘者通过指定链接进入在线面试；在 GitHub 场景中，评论者以技术排查或依赖修复名义留下操作指引，诱导开发者下载 `Ferret` 家族投递器。

#### 阶段 2：伪造音视频故障提示诱导安装 VCam / CameraAccess / versus.pkg

* **行为序列与强迫交互**：
  1. 求职者打开假面试网页后，页面刻意抛出摄像头或麦克风异常报错，声称无法正常加入视频通话。
  2. 网页提示目标下载并运行所谓的必备会议插件或摄像头修复程序（如 `VCam`、`CameraAccess` 或苹果安装器 `versus.pkg`），从而将未签名或签有有效开发者证书的恶意包侧载至 macOS 终端。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 面试链接页面向目标抛出错误提示，并要求其安装或更新诸如 `VCam` 或 `CameraAccess` 等虚拟会议必需软件后方可继续面试。

#### 阶段 3：提权安装并弹出高仿 Gatekeeper 损坏弹窗掩护后台执行

* **行为序列与强迫交互**：
  1. 受害者运行 `versus.pkg` 并输入系统管理员密码完成提权安装后，`postinstall.sh` 脚本将 `zoom`、`InstallerAlert.app` 与 `versus.app` 释放至 `/var/tmp/`（并将执行日志写入 `/tmp/postinstall.log`）。
  2. 脚本先在后台拉起恶意 `zoom` 二进制，随后等待 2 秒启动 `InstallerAlert.app` 并调用 `/tmp/versus.app`（内置 `AlertMsg` 可执行文件及体积达 120.5 MiB 的伪装资源 `resource4.png`）。
  3. 屏幕前台随即弹出高仿 macOS Gatekeeper 风格的系统报错框，刻意误导受害者以为安装包已损坏且程序未能运行，从而打消疑虑并放弃排查。
* **真实诱骗原话 / 界面文案**：

> **【恶意二进制内嵌假系统报错弹窗文案】**
> * `"This file is damaged and cannot be opened"`（“此文件已损坏，无法打开”——`versus.app` 故意模仿 macOS Gatekeeper 拦截提示，欺骗受害者误以为软件未成功执行）

![阶段 3 实景（报告原图）：versus.pkg 安装包内部结构，包含伪装报错弹窗应用 versus.app（AlertMsg）、InstallerAlert.app 及恶意 zoom 二进制文件](../../assets/report_screenshots/p1_perm/www-sentinelone-com-4ed8565d26_1831fc47.png)

#### 阶段 4：LaunchAgent 持久化、C2 联机与 Dropbox 数据窃密

* **行为序列与强迫交互**：
  1. 在假报错弹窗掩护下，伪造的 `zoom` 二进制外联仿冒域名 `zoom.callservice[.]us`，并在用户目录写入 LaunchAgent `~/Library/LaunchAgents/com.zoom.plist`（故意近似合法 Zoom 的 `us.zoom.ZoomDaemon.plist`）。
  2. 该持久化项指向伪装成系统日志守护进程的二阶段路径 `/private/var/tmp/logd`（真实 macOS `logd` 并不位于 `/private/var/tmp/`）。
  3. 同步运行的 `InstallerAlert` 与早期 `ChromeUpdate`（代码相似度达 86%）、`com.apple.secd`（`FRIENDLYFERRET_SECD`）等后门及窃密模块，通过 `api.ipify.org` 解析受害主机公网 IP，并调用 Dropbox OAuth2 与文件上传接口将窃取的凭据与主机数据外传至攻击者云盘。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文案。

---

### 真实样本静态逆向与代码对抗特征

* **双面欺骗与体积膨胀**：`versus.pkg` 内部同时封装真正执行窃密的后门组件（`InstallerAlert.app` 与 `zoom`）以及专职屏幕欺骗的 `versus.app`（`AlertMsg`）；其中 `versus.app/Contents/Resources/resource4.png` 体积高达 120.5 MiB，远超常规图标资源尺寸，用于干扰沙箱或静态分析。
* **合法签名滥用与快速切换**：`FlexibleFerret` 曾使用苹果开发者证书 `Liseth Alejandra Trujillo Garcia`（Team ID `58CD8AD5Z4` / Dev ID `VFYPGAKSLY`）签名以绕过未签名阻断；在部分渠道及证书吊销后，团伙则灵活切换回无签名的 `ChromeUpdate` / `ffmpeg.sh` 功能等效变种。
* **系统路径与持久化仿冒**：
  * LaunchAgent 标签采用 `com.zoom.plist` 仿冒正版 `us.zoom.ZoomDaemon.plist`，并把二阶段载荷隐藏于 `/private/var/tmp/logd` 冒充系统统一日志进程 `logd`；另一变种则直接以 `com.apple.secd` 命名伪装系统安全守护进程。
  * Go 语言编写的 `ChromeUpdate` / `InstallerAlert` 变种在 `__TEXT.__cstring` 段内硬编码 `api.ipify.org` 及 Dropbox API 端点以实现标准化云盘回传。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SentinelOne: macOS FlexibleFerret & Fake VCam Interviews](https://www.sentinelone.com/blog/macos-flexibleferret-further-variants-of-dprk-malware-family-unearthed)
