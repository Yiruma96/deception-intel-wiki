# [事件] Sequoia新版拦截上线后窃密木马定制磁盘映像背景图分步诱导点击仍要打开绕过案

* **攻击类型**：社会工程学诱导与防御规避（Gatekeeper 绕过） · 凭据与授权窃取 · 持久化驻留与数据外传
* **活跃时间与地区**：2025 年 7 月观测、2025 年 9 月披露 · 全球 macOS 用户（含企业环境）；Trend Micro MDR 在多台受感染 macOS 终端（含 macOS Sequoia 15.5/15.6）中捕获该活动。
* **涉事软件与样本**：伪装破解软件（如仿冒 CleanMyMac 等 macOS 实用工具，文件名为随机版本号磁盘映像 `Installer_v.2.13.dmg` 等）；恶意家族 Atomic macOS Stealer（AMOS，检测名 `Trojan.MacOS.Amos.PFH` / `TrojanSpy.MacOS.AMOS.MANP`，归因关联组织 `Water Daruanak`）；核心恶意二进制 `.helper`（SHA-1：`41008d8a157784dfdde11cac20653b1af2ee8cd9`）；主要涉案基础设施包括破解站 `haxmac[.]cc`、轮换落地页（`misshon[.]com`、`ekochist[.]com`、`toutentris[.]com`）、脚本分发域（`goatramz[.]com`、`letrucvert[.]com`）及外传域名 `sivvino[.]com`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：破解软件引流与动态跳转分发

* **行为序列与强迫交互**：
  1. 受害者在第三方破解软件站 `haxmac[.]cc` 搜索并点击下载仿冒的“CleanMyMac”等 macOS 应用。
  2. 点击下载按钮后，页面通过轮换短生命周期跳转域进行操作系统指纹识别，将 macOS 访客定向至动态轮换的 AMOS 诱导落地页。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼与破解软件落地页按钮文案】**
> * `"Download Now"`（立即下载）
> * `"Download for MacOS"`（下载 macOS 版本）

![阶段 1 实景（报告原图）：受害者通过 Chrome 访问破解软件站 haxmac.cc 的初始引流遥测链路](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_51e75e42.png)

#### 阶段 2：双路径 Gatekeeper 规避引导（磁盘映像指示与终端粘贴）

* **行为序列与强迫交互**：
  1. **路径一（恶意 `.dmg` 挂载引导）**：落地页提供带随机版本号的未公证 `.dmg` 安装映像；挂载打开后，映像窗口展示进一步安装指引，试图引导用户面对 macOS Sequoia 收紧的 Gatekeeper 拦截，通过“系统设置 → 隐私与安全性 → 安全性”寻找 `"Open Anyway"`（仍要打开）并输入管理员密码豁免运行。Trend Micro 在 macOS Sequoia 15.5/15.6 实测显示，新版 Gatekeeper 对未公证 `.dmg` 仍强拦截，即使强点 `"Open Anyway"` 亦无法完成安装。
  2. **路径二（终端复制粘贴绕过）**：为应对 Sequoia 拦截升级，同一落地页同步采用类 ClickFix 的交互话术，直接诱导用户打开 macOS 终端并粘贴执行远端下载脚本，借用户主动执行绕过 Gatekeeper 校验。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Gatekeeper 触发提示与页面安装引导）】**
> * 面对系统拦截提示 `"Apple could not verify “Installer” is free of malware...."`（Apple 无法验证“Installer”不含恶意软件……），恶意安装指引及同类绕过话术企图引导用户前往“隐私与安全性”点击 `"Open Anyway"`（仍要打开）强行安装；落地页另一分支则直接指示用户复制并粘贴终端命令以完成安装。

#### 阶段 3：伪造系统偏好设置密码框与 TCC 自动化授权诱导

* **行为序列与强迫交互**：
  1. 终端脚本拉取执行后立即自动关闭终端窗口以消除疑虑，随即弹出伪装为 `"System Preferences"`（系统偏好设置）的密码输入框要求输入本机登录密码。
  2. 恶意脚本通过本地目录服务校验密码正确性；若用户输入错误，伪造密码框将循环弹出直至捕获真实密码。
  3. 获取正确密码后，系统弹出 TCC 自动化授权框，提示 `"Terminal"` 请求控制 `"Finder"`，诱导用户点击 `"Allow"`（允许）以放行后续文件与凭据访问。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（伪造密码框与系统授权弹窗）】**
> * 伪装为 `"System Preferences"`（系统偏好设置）的对话框反复要求输入用户密码以继续安装；随后弹窗提示 `"Terminal"` 请求访问控制 `"Finder"` 应用，诱导点击 `"Allow"`（允许）。

#### 阶段 4：持久化驻留、全量窃密与压缩外传

* **行为序列与强迫交互**：
  1. 落地脚本在通过虚拟化环境检测后，利用窃取的管理员密码向系统 `LaunchDaemons` 写入配置（`com.finder.helper.plist`），结合用户目录下的隐藏脚本（`.agent`）循环拉起隐藏窃密主程序（`.helper`）实现开机自启与持久驻留。
  2. 窃密载荷批量收集系统配置、明文用户密码、macOS 钥匙串数据库、主流浏览器（Chrome、Firefox、Safari 等）凭据与 Cookie、加密货币钱包（含 Binance、TonKeeper）、Telegram、OpenVPN 配置、Apple Notes 及常见个人目录文档，打包压缩为 `/tmp/out.zip` 并经 HTTPS 外传至攻击者服务器，同时清理临时痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：AMOS 从破解站引流、双路径执行、LaunchDaemon 持久化、TCC 授权到批量窃密外传的完整攻击链](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_5d162413.png)

![阶段 4 实景（报告原图）：Trend Vision One 捕获的密码弹窗捕获、浏览器凭据访问与敏感信息外传等关联告警视图](../../../../assets/report_screenshots/p1_perm/www-trendmicro-com-a8364513e4_3687fbd8.png)

---

### 真实样本静态逆向与代码对抗特征

* **动态跳转与双轨投递架构**：攻击基础设施频繁轮换跳转域名与落地页脚本链接，以对抗静态 URL 封禁；并在 macOS Sequoia 强化未公证 `.dmg` 拦截后，将传统挂载映像引导与终端手动执行并行组合，把绕过安全边界的操作转嫁给用户交互。
* **脚本驱动的密码校验与反分析机制**：二阶段载荷采用 `osascript` 运行的 AppleScript（`/tmp/update`），启动前通过查询硬件与内存配置识别虚拟化分析环境（如 QEMU、VMware、KVM 及特定序列号特征），命中即中止执行；在凭据窃取环节循环弹出伪造系统密码框并联动本地认证接口验证输入有效性。
* **提权持久化与敏感资产收割**：借助捕获的管理员口令注册系统级守护进程配置，在非 root 当前登录用户上下文中持续重启隐藏窃密二进制，集中复制钥匙串与浏览器凭据库并归档外传后删除本地缓存。
* **端侧防御要点**：结合用户安全意识（拒绝破解软件与网页终端复制粘贴指令）与终端行为检测，重点关联非预期终端拉起 `osascript` 密码输入框、集中读取浏览器凭据/钥匙串数据库、非授权写入 `LaunchDaemons` 以及异常归档外连等高风险行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [An MDR Analysis of the AMOS Stealer Campaign Targeting macOS via Cracked Apps - Trend Micro](https://www.trendmicro.com/en/research/25/i/an-mdr-analysis-of-the-amos-stealer-campaign.html)
  * [How to fix macOS cannot verify that this app is free from malware - Moonlock](https://moonlock.com/macos-cannot-verify-this-app-is-free-from-malware-error)
