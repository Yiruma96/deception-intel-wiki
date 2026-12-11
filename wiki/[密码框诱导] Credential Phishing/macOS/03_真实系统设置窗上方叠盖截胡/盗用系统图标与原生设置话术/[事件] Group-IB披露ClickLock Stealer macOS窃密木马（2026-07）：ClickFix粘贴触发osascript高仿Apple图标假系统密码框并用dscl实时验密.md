# [事件] Group-IB披露ClickLock Stealer macOS窃密木马（2026-07）：ClickFix粘贴触发osascript高仿Apple图标假系统密码框并用dscl实时验密

* **攻击类型**：ClickFix 终端命令诱导、强迫锁机交互与模块化信息窃密（仿冒验证页诱导粘贴执行脚本 + 假系统密码框本地实时验密 + 亚秒级桌面进程强杀胁迫 + 持久化后门驻留）
* **活跃时间与地区**：自 2026 年 5 月起持续活跃，2026 年 6 月 9 日首个编排脚本上传 VirusTotal（初始检出率为 0），2026 年 6 月 16 日至 7 月 16 日由 Group-IB 正式披露并获多家安全机构跟进通报 · 覆盖全球 **33 个国家和地区**（其中超 **50%** 受害者位于欧洲） · 定量指标：两个月内已导致 **至少 100 名** macOS 用户受害，针对 **8 款**浏览器、**31 款**加密货币钱包扩展、**7 款**密码管理器扩展、**8 款**独立桌面钱包及 **6 条**公链地址实施洗劫
* **涉事软件与样本**：
  * **恶意家族**：`ClickLock Stealer`（Malwarebytes 检出名 `MacOS.Stealer.ClickLock`；Symantec 检出特征 `ACM.Icacls-Lnch!g1` / `Trojan Horse`）
  * **仿冒诱饵与系统组件**：仿冒 Cloudflare 人机验证进度页、AI 工具 `Claude` 或系统清理工具页面；滥用原生 `Terminal.app`、Shell 解释器、`osascript`、`dscl` 及 `NotificationCenter`
  * **分发与外传基础设施**：被入侵 WordPress 站点 `panalobet[.]ph`（托管 `chromer.txt`、`zsh.txt`、`finderv2.jpg`、`deng.php`）、`store.grafsynergy[.]com`（托管 `goyim`）、`cottonbox[.]co[.]il`（托管 `hbd`）；外传全部依托 3 个 Telegram Bot（`api[.]telegram[.]org` `sendDocument` 接口，无独立传统 C2 服务器）
  * **样本文件与哈希**：
    * 初始编排脚本 SHA-256：`3ce0504ba65f8d56f83d7fef45faeaeb31e4e5aa9b872b56610b5f2558231caa`
    * `script.sh`（编排器，SHA-1：`d9617710d4ed8e9b87f6fee0b7014c4101effba0`）
    * `Chrome[.]txt` / `chromer.txt`（钥匙串窃密模块，SHA-1：`b67aa4f598c0ea625a7409ea7884e10a7bc9c3ff`）
    * `Zsh[.]txt` / `zsh.txt`（凭据窃密模块，SHA-1：`8dda05168ea8610a2449419a47517bc32823d6ec`）
    * `finderv2[.]jpg`（加密资产窃密模块，SHA-1：`0a1fb016bd10bac5455175c79aa4511e5ff1a330`）
    * `goyim`（GSocket 后门安装器，SHA-1：`2fc970e25570532f9cbe33b7ebfe1f0383a7341a`）
    * 其余关联文件：`plist[.]css`、`chrome[.]js`、`deng.php`、`hbd`
  * **落地持久化与进程伪装**：`$HOME/[.]cacheb/`（隐藏暂存目录）、`/tmp/`（存放定制 Apple 弹窗图标）、`~/Library/LaunchAgents/com[.]authirity[.]plist` 与 `~/Library/LaunchAgents/com[.]chromer[.]plist`、`~/Library/Application Support/iCloudsync`（复用约 80% 源码的 `GSocket` 二进制，运行时进程伪装为 `SystemUIServerl`）
  * **高危权限与边界**：无需系统漏洞或提权漏洞，依赖用户自身 `Terminal.app` 执行上下文（及可能已授予 Terminal 的 TCC 完全磁盘访问权限 Full Disk Access）与真实 macOS Keychain 授权弹窗

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix 伪装验证页诱导粘贴执行终端命令

* **行为序列与强迫交互**：
  1. 攻击者通过 SEO 投毒、社交链接或入侵合法 WordPress 站点投放 ClickFix 钓鱼页面，仿冒 Cloudflare 浏览器人机验证、`Claude` 或系统清理工具。
  2. 页面将恶意脚本执行包装为必需的 `"human verification"`（“人机验证”）或快速修复步骤，指示用户打开 macOS `Terminal` 粘贴剪贴板命令并按 Return 执行。
  3. 编排脚本启动后立即禁用键盘中断以阻止 `Ctrl+C` 终止并隐藏光标，同时在终端内渲染仿冒 Cloudflare 浏览器验证的加载进度条动画掩护后台拉取四大组件至 `$HOME/[.]cacheb/`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术与引号词组】**
> * 钓鱼页面将打开终端粘贴并回车执行命令包装为必经的 `"human verification"`（“人机验证”）或快速修复（quick fix）操作；脚本随后在终端绘制仿冒 Cloudflare 人机验证进度条（fake Cloudflare progress bar）与浏览器验证流程动画以分散受害者注意力。

#### 阶段 2：osascript 高仿 Apple 图标密码框渲染与 dscl 实时验密

* **行为序列与强迫交互**：
  1. 脚本拉取预下载至 `/tmp/` 的仿 Apple 官方图标，并读取当前系统登录用户名环境变量 `$USER`。
  2. 凭据窃密模块调用 macOS 原生 `osascript` 弹出带 Apple 图标与受害者真实用户名的假系统密码输入框，诱骗输入开机登录密码；同期钥匙串模块向 macOS 请求读取 `Chrome Safe Storage` AES 密钥，触发真实系统 Keychain 授权提示。
  3. 受害者输入任何口令后，模块立即在后台调用目录服务工具 `dscl /Local/Default -authonly "$USER"` 实时核验密码真伪——仅在本地验证通过后才将该真实密码连同系统指纹外传，否则继续循环索要。
* **真实诱骗原话 / 界面文案**：原文未披露假密码弹窗内部的具体提示语（界面核心视觉要素为 `/tmp/` 下预置的仿 Apple 官方图标及受害者真实 `$USER` 账号名）。

#### 阶段 3：拒密后触发双 LaunchAgent 持久化与 210ms 强杀桌面锁机逼宫

* **行为序列与强迫交互**：
  1. 若受害者对弹窗起疑并点击取消，编排器不会退出，而是通过 `plist[.]css` 与 `chrome[.]js` 在 `~/Library/LaunchAgents/` 写入 `com[.]authirity[.]plist` 与 `com[.]chromer[.]plist`（配置 `RunAtLoad=true`），确保下次登录自动重启窃密弹窗。
  2. 随后木马启动以 **210 毫秒**为间隔、最长持续 **83 小时**的高频进程强杀循环，反复终止 `Finder`、`Dock`、`Terminal`、`Activity Monitor`、`Console`、`System Settings`、`Spotlight` 及所有主流 Web 浏览器（亦存在保留 `Terminal` 而强杀其余全部可见进程的变体），使桌面彻底瘫痪、仅留密码框可交互，直至受害者被迫交出真实密码；钥匙串模块对真实 Keychain 授权框采用同类强杀逼迫策略。
  3. 与此同时，一条并行循环连续强杀 `NotificationCenter` 约 **6 小时**，静默压制 Gatekeeper 及系统安全告警弹窗。
* **真实诱骗原话 / 界面文案**：原文未披露锁机循环阶段的新增弹窗文字（主要通过瘫痪桌面环境实施交互胁迫）。

#### 阶段 4：全量资产洗劫、Telegram 外传、自毁清理与 GSocket 后门留驻

* **行为序列与强迫交互**：
  1. 取得真实系统密码与 `Chrome Safe Storage` AES 密钥后，窃密模块可在离线状态下解密 Chromium 系浏览器（Chrome、Edge 等共 8 款浏览器）的 `Login Data` 与 `Cookies` SQLite 数据库。
  2. 加密资产与凭据模块联合遍历 **31 款**钱包扩展（含 `MetaMask`、`Phantom` 的 LevelDB 保险库）、**7 款**密码管理器扩展、**8 款**独立桌面钱包、**6 条**公链地址、Shell 命令历史与 FTP 凭据，打包通过 Telegram Bot `sendDocument` API 外传至攻击者频道。
  3. 外传结束后，窃密脚本篡改文件时间戳、卸载临时 `LaunchAgent` 并自删除以抹除痕迹；唯独 `goyim` 部署的魔改开源 `GSocket` 反向 Shell 后门伪装为 `~/Library/Application Support/iCloudsync`（进程名 `SystemUIServerl`）并通过 `crontab`、Shell RC 文件及 `LaunchAgent` 长期留驻主机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---


![阶段 1 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：Terminal 中渲染伪造的 CLOUDFLARE CAPTCHA ACCESS CONTROL 动画进度条](../../../../assets/samples/macos/3ce0504ba65f_sequoia_ai_step1.png)

![阶段 2 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：在伪造 Cloudflare 进度条前方弹出仅含 Submit 单按钮的 Permission Required 假系统密码框](../../../../assets/samples/macos/3ce0504ba65f_sequoia_ai_step2.png)

![阶段 3 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：输入错误口令 wrong123 后弹出 as critical 级别的 Incorrect password 告警框](../../../../assets/samples/macos/3ce0504ba65f_sequoia_ai_step3.png)

![阶段 4 实景（本机 macOS 15.8.3 Sequoia 实机交互实拍）：确认错误告警后立即原位重弹单按钮 Permission Required 密码框且按 Esc 无法逃脱](../../../../assets/samples/macos/3ce0504ba65f_sequoia_ai_step4.png)

### 真实样本静态逆向与代码对抗特征

* **静默模块化投递与扩展名混杂**：载荷伪装为 `.txt`、`.jpg`、`.css`、`.js`、`deng.php` 等常见静态或网页资源扩展名托管于被入侵 WordPress 站点，首次上传 VirusTotal 检出率为 0；全程在用户自身权限上下文执行，无需利用内存漏洞或系统提权漏洞。
* **假系统鉴权与强迫交互机制**：结合 `/tmp/` 外置图标、`$USER` 身份拼接与 `osascript` 对话框构建高仿系统鉴权界面，并通过 `dscl` 本地目录服务认证接口过滤无效口令；配合双 `LaunchAgent` 与亚秒级（210ms）桌面核心进程强杀及 `NotificationCenter` 抑制循环形成强迫交互死锁，仅留安全模式（Safe Mode）强制重启可中断未输入前的残留驻留。
* **后门复用与防御要点**：后门复用约 80% 开源 `GSocket` 代码并仿冒系统组件名称，外传完全寄生于 `api[.]telegram[.]org` 加密通道。端侧检测应重点监控 `osascript` 调用外部 `/tmp/` 图标并紧跟 `dscl` 认证探测的行为链、亚秒级高频强杀 `Finder`/`Dock`/`NotificationCenter` 进程树，以及 `Terminal.app` 对敏感浏览器目录与 TCC 完全磁盘访问边界的异常遍历。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickLock Stealer: Paste Once, Lose Everything - Group-IB](https://www.group-ib.com/blog/clicklock-stealer-macos-malware)
  * [New ClickLock Stealer macOS Malware Across 33 Countries & Terminal Full Disk Access TCC Monitoring - RH-ISAC](https://rhisac.org/threat-intelligence/new-clicklock-stealer-macos-malware-spread-via-clickfix-campaign)
  * [Modular macOS Stealer ClickLock Uses Kill Loops to Force Password Entry - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/clicklock-macos-stealer-clickfix)
  * [New ClickLock Stealer Kills Visible Processes to Lock Your Mac Until You Hand Over Password & Drops GSocket - Malwarebytes](https://www.malwarebytes.com/blog/news/2026/07/new-clicklock-stealer-locks-your-mac-until-you-hand-over-your-password)
  * [ClickLock Stealer Bypasses macOS Security With Social Engineering, Process Killing - SecurityWeek](https://www.securityweek.com/clicklock-stealer-bypasses-macos-security-with-social-engineering-process-killing)
* 本机断网隔离 macOS 15.8.3 Sequoia（x86_64 KVM）AI 视觉交互实拍取证：`样本总库_All_Samples/runtime_screenshots/macos_live/3ce0504ba65f_sequoia_ai_step1..4.png`
