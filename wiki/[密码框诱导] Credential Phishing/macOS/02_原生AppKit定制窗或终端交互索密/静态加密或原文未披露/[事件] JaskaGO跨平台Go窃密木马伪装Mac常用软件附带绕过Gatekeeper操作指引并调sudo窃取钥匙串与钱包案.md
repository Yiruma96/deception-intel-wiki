# [事件] JaskaGO跨平台Go窃密木马伪装Mac常用软件附带绕过Gatekeeper操作指引并调sudo窃取钥匙串与钱包案

* **攻击类型**：macOS/Windows 跨平台 Go 窃密与远控木马 / 仿冒知名软件下载诱骗 + 钥匙串与加密钱包收割
* **活跃时间与地区**：2023 年 12 月（AT&T Alien Labs 于 2023-12-19 披露，Apple XProtect v2176 于 2023-12-20 收录相关变种特征） · 全球（面向 macOS 与 Windows 双平台） · 原文未披露具体感染规模或涉案金额
* **涉事软件与样本**：
  * 恶意家族：`JaskaGO`（亦被关联为 Apple/XProtect 所称的 `CherryPie` / `Gary-Stealer` 变种）
  * 伪装投放载体：仿冒知名剪辑与常用工具的名称分发，包括磁盘映像 `"Capcut_Installer_Intel_M1.dmg"` 与应用包 `"Capcut Studio.app"`（可执行路径 `Capcut Studio.app/Contents/MacOS/Capcut Studio`）
  * 持久化与高危模块：持久化配置路径 `/Library/LaunchAgents/service...plist`（普通权限）或 `/Library/LaunchDaemons/Init...plist`（root 权限）；核心 Go 包 `motionapp/client/grinch`、`service.(*darwinLaunchdService)`、`mac/system.GetKeychain`、`system.RunCommandWithSudo`、`_motionapp/client/modules.downloadBinary`
  * 注：本地归档的 Objective-See 报告未附带样本 SHA-256 哈希，亦未记录网页端下载说明原文

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒热门软件分发引流

* **行为序列与强迫交互**：
  1. 攻击者在盗版或仿冒软件下载页面投放跨平台 Go 语言木马，利用与知名正版软件高度相似的文件名（如 `"Capcut_Installer_Intel_M1.dmg"`）诱导 macOS 用户下载执行。
  2. 本地归档的 Objective-See 报告侧重样本持久化与静态符号逆向，未保留下载页面完整图文诱骗文本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：伪装应用启动与 `launchd` 分级持久化

* **行为序列与强迫交互**：
  1. 受害者运行伪装的 `"Capcut Studio.app"` 后，木马通过 `service.(*darwinLaunchdService).Install` 结合 `getServiceFilePath` 建立驻留。
  2. 程序依据当前是否具备 `root` 权限自适应落盘：常规用户权限写入 `/Library/LaunchAgents/service...plist`，若已获 `root` 权限则部署系统级守护进程 `/Library/LaunchDaemons/Init...plist`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：口令获取、`GetKeychain` 导出与 `sudo` 提权执行

* **行为序列与强迫交互**：
  1. 样本依赖已获取的受害者本机登录密码，通过 `mac/system.GetKeychain` 模块导出 macOS 钥匙串凭据。
  2. 在需要特权操作时，木马调用 `system.RunCommandWithSudo` 与 `system.RunExecutableWithSudo`，通过标准输入将用户密码喂给 `sudo -S` 进程以执行任意高权限指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：浏览器凭据、加密货币钱包及定向文件窃密与远控

* **行为序列与强迫交互**：
  1. `grinch` 模块遍历 `BrowserList` 中的 Chromium 与 Firefox 浏览器配置（`GetChromiumProfileData`、`GetFirefoxProfileData`、`GetLogins`、`GetBrowsersCreds`），窃取 Cookie 与账号密码。
  2. 同时按服务端下发的动态目标清单搜刮浏览器加密货币钱包扩展（`GetWallets`、`processWallet`）及指定目录文件（`FileGripper` 按扩展名与体积过滤），并支持通过 `modules.downloadBinary` 拉取执行后续载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Go 语言符号与模块化结构**：借助 `nm` 与 `c++filt` 对 Mach-O 二进制 `Capcut Studio` 进行符号分析，可见完整且未混淆的 Go 包组织，核心涵盖窃密引擎 `motionapp/client/grinch`（`Browser`、`Grincher`、`FileGripper` 类）、持久化服务 `service.(*darwinLaunchdService)`、系统提权与钥匙串模块 `mac/system` 及载荷下载模块 `_motionapp/client/modules`。
* **权限自适应持久化逻辑**：反汇编 `getServiceFilePath` 显示其通过路径字符串拼接区分用户态与系统态持久化路径，以单一编译产物覆盖普通用户与高权限运行环境。
* **基于密码复用的非交互式提权模式**：`RunCommandWithSudo` 底层调用 `os/exec` 启动 `sudo -S` 并通过格式化写入向管道输入已截获口令（含 `"failed to write password"` 报错分支），将静态凭据窃取直接转化为后续持久化守护进程安装与任意命令执行能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [The Mac Malware of 2023: JaskaGO Gatekeeper Bypass Instructions, GetKeychain & RunCommandWithSudo - Objective-See](https://objective-see.org/blog/blog_0x77.html)
