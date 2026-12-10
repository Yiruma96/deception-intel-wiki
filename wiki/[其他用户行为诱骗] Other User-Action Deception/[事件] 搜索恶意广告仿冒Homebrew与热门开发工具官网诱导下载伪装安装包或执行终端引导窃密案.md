# [事件] 搜索恶意广告仿冒Homebrew与热门开发工具官网诱导下载伪装安装包或执行终端引导窃密案

* **攻击类型**：搜索引擎恶意广告与搜索投毒（Malvertising / SEO Poisoning） · 终端命令执行与系统提权诱导 · macOS 信息窃密与远控后门植入
* **活跃时间与地区**：2021 年 7 月起持续演化至 2025 年 5 月（Homebrew 恶意广告案由 Bitdefender 于 2025 年 1 月 22 日披露；`macOS.ZuRu` 篡改 Termius 变体于 2025 年 5 月下旬披露，此前自 2021 年起持续活跃并于 2024 年 1 月引入 Khepri 框架） · 全球 macOS 开发者与运维人群（`ZuRu` 早期主要借百度搜索投毒触达运维用户） · 报告披露 AmosStealer 按月订阅价为 1,000 美元/月，伪装 Termius 映像因夹带恶意程序由正版约 225 MB 增至 248 MB
* **涉事软件与样本**：
  * **Homebrew 仿冒案**：冒充开源包管理器 Homebrew（广告展示正版域 `brew.sh`，实际跳转仿冒域 `brewe[.]sh`），投递 macOS 窃密木马 `AmosStealer`（又称 Atomic Stealer）
  * **Termius / ZuRu 篡改案**：冒充跨平台 SSH 与服务器管理工具 `Termius`（伪装映像 `Termius9.5.0.dmg`，基础设施 `download.termius[.]info`、`ctl01.termius[.]fun`）及历史目标 iTerm2、SecureCRT、Navicat、Microsoft Remote Desktop for Mac；投递临时自签名（ad hoc signature）的 `macOS.ZuRu` 加载器及定制版开源 `Khepri` 远控信标

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告网址伪装与搜索结果投毒引流

* **行为序列与强迫交互**：
  1. **案例 A（Homebrew，2025 年 1 月）**：开发者在 Google 检索 Homebrew 时，搜索结果顶部出现多个赞助广告；攻击者将广告展示地址伪装为官方 `"brew.sh"`，但点击后实际重定向至仅相差一个字母的仿冒站点 `brewe[.]sh`。
  2. **案例 B（macOS.ZuRu / Termius，2021–2025 年）**：攻击者长期借助搜索引擎结果投毒与伪装下载渠道，针对检索 iTerm2、SecureCRT、Navicat 及 Termius 等运维工具的 macOS 开发者投放被篡改的安装包。
* **真实诱骗原话 / 界面文案**：

> **【搜索广告展示网址伪装】**
> * 恶意 Google 广告直接将展示 URL 伪装为正版官方域名 `"brew.sh"`，诱导开发者误认官方入口并点击跳转至 `brewe[.]sh`。

#### 阶段 2：克隆官网引导粘贴终端命令或挂载篡改映像

* **行为序列与强迫交互**：
  1. **案例 A（Homebrew）**：仿冒网页复刻正版 Homebrew 官网布局与安装向导，展示一条伪装的 `cURL` 终端安装命令，诱导用户复制并粘贴至 macOS 或 Linux 终端运行。
  2. **案例 B（macOS.ZuRu / Termius）**：受害者下载并挂载高仿磁盘映像 `Termius9.5.0.dmg`，获取被替换签名并夹带恶意二进制文件的 `Termius.app`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒 Homebrew 站点向访问者提供与正版类似的安装指引与终端命令，鼓励用户将该命令粘贴到 macOS 或 Linux 的终端（Terminal）中执行以安装 Homebrew。

#### 阶段 3：端内命令执行与系统提权弹窗授权

* **行为序列与强迫交互**：
  1. **案例 A（Homebrew）**：用户在终端粘贴并回车执行恶意安装命令后，直接拉取并运行 `AmosStealer` 窃密载荷。
  2. **案例 B（macOS.ZuRu / Termius）**：用户启动被篡改的 `Termius.app` 后，内嵌恶意辅助组件一面拉起原始合法组件保持应用表面正常，一面后台启动加载器（`.localized`），并弹出高权限请求诱导用户授予管理员权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：窃取凭据钱包或建立持久化远控后门

* **行为序列与强迫交互**：
  1. **案例 A（Homebrew）**：`AmosStealer` 收集受感染 macOS 主机上的账户凭据、浏览器数据与加密货币钱包信息并外传。
  2. **案例 B（macOS.ZuRu / Termius）**：获得高权限后，`ZuRu` 写入伪装成系统标签的域级 `LaunchDaemon` 定时驻留项，拉取并运行定制版 `Khepri` 远控信标，以 5 秒高频心跳经 53 端口维持隐蔽远程控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **内嵌辅助应用替换与临时自签名**：相较早期修改主程序动态库加载指令的做法，2025 年新版 `macOS.ZuRu` 改以木马二进制替换 `Termius Helper.app` 原程序（将合法原程序重命名保留以保证功能正常），并为篡改后的应用包重新施加临时自签名（ad hoc signature）以通过系统签名格式校验。
* **弃用授权接口提权与系统级驻留**：恶意加载器调用 macOS 已弃用的安全框架提权接口向用户索取管理员权限，将副本写入共享目录并配置每小时运行的系统守护进程，同时使用文件锁确保单实例运行。
* **自定义混淆更新与定制远控信标**：加载器通过远端哈希校验实现二阶段载荷动态更新，并以自定义多字节异或及算术混合逻辑混淆下载载荷；最终执行的 `Khepri` 通用架构信标面向 macOS Sonoma 14.1 及以上版本，采用伪装诱饵域名与高频心跳维持通信。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Criminals Use Fake Mac Homebrew Google Ads in New Malicious Campaign - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/criminals-use-fake-mac-homebrew-google-ads-in-new-malicious-campaign)
  * [ZuRu Resurfaces: Modified Khepri C2 Hides Inside Doctored Termius App - SentinelOne](https://www.sentinelone.com/blog/macos-zuru-resurfaces-modified-khepri-c2-hides-inside-doctored-termius-app)
