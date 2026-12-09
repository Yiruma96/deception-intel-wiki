# [事件] ClickLock与MacSync与AmnesiaStealer的macOS伪验证命令诱导

* **攻击类型**：ClickFix 命令诱导（伪造 AI 官方安装指南 / 伪造 GitHub 下载页 / 假 Cloudflare 验证 + 恶意终端管道下载）与 macOS TCC 权限欺骗及应用篡改窃密
* **活跃时间与地区**：2024 年 7 月 – 2026 年 8 月（Banshee 活跃于 2024 年 7–11 月且源码泄露后仍见衍生钓鱼；ClickLock、MacSync、AmnesiaStealer 披露于 2026 年 7–8 月） · 欧洲、北美及全球 macOS 终端（Check Point 提及截至 2024 年 macOS 全球约 1.004 亿用户、占 PC 市场 15.1%；Banshee 加密变种跨越 26+ 场活动、曾以 \$1,500/月或 \$2,999–\$3,000 作为 Stealer-as-a-Service 售卖，源码泄露前曾标价 1 BTC 或 \$30,000）
* **涉事软件与样本**：
  * **MacSync Stealer & RAT**（AMOS 谱系，`Version: 1.1.2_release`，`Build Tag: Build 1`）：借 Google 付费广告（`gad_campaignid=23991223358`）引流至真实域名 `claude.ai/share/<id>`；投递基础设施 `agenticsora[.]com`、`malwareaudit[.]com`；面板 IP `103.216.221[.]95`；RAT TLS C2 `85.206.161[.]241:8443`；助记词回传域名 `main.sdhomeinspectors[.]com`、`main.southcarolinacounselor[.]com`；篡改钱包 `Ledger Wallet.app`、`Ledger Live.app`、`Trezor Suite.app`；伪装 `com.apple.<8hex>.hcpi` 及 `"Screen Recording"`（`com.apple.<8hex>.capture.app`）；SHA-256：`3db8befc08dc02ab7a76b5193abd81653775e8f3ceac5864c7c2188b2dbd3c54`（Dynamic AppleScript）、`3ae26ed89d3a1a140edc89ca78513aba2895789ed0d0f64cad6605b6f2347c7e`（Agent RAT Mach-O）、`78dea0693ac2d70bdf8be7588667a75910e43fd84397ad484e710e37369a30f7`（Capture agent bundle）、`9c09c303fa058c2d3e179969bd58ca5523775ff2d310fb2f8266ac74cb21ee81`（ScreenCap Mach-O）、`071bd109208eb1080ef525b5be394244cec467c59ffef5b8782cfb5e4850401d`（Ledger Wallet trojan）、`31566a1df7070f30cb990aa5eab310c1d4e0266c8776e9438138e5438ec1cff8`（Ledger Live trojan）、`230dff4bf9442a951dcd6898b2110924969a20668c20a43e3ceed6fcef65963e`（Trezor Suite trojan）
  * **AmnesiaStealer**：伪造 GitHub 页面 `github.aoitour[.]com`；面板及下载域 `debug.allllowef[.]space`（`/d/command?t=<token>&b=se`）；ZIP 口令 `dulin`；落地路径 `/tmp/.com.apple.dt.<rand>`；Rust 通用 Mach-O SHA-256：`de5748aac4a4d4cb48cf050652679e6bc49eda33d9ffaa0d280b578122fab55a`（Stage 1 窃密器）、`e853748ca8f9a5a9168263617409a9039ab09f4ffc7d860374c1e3b0b67b31a5`（Stage 2 `stream_module`）
  * **ClickLock Stealer**：`script.sh`（注：本次归档关联的 Group-IB 抓取缓存仅保留站点导航片段，ClickLock 细节沿用已有档案记录并结合完整披露报告交叉印证）
  * **Banshee Stealer**：运营账号 `@kolosain` / `@0xe1`；C2 `41[.]216[.]183[.]49`；仿冒软件下载域 `api7[.]cfd`（`Telegram.dmg`）、`coincapy[.]com`（`TradingView.dmg`）、`fotor[.]software`（`MediaKIT.dmg`、`Contract.dmg`）及伪造 GitHub 仓库（双平台波次向 Windows 投递 **Lumma Stealer**）；Banshee SHA-256：`00c68fb8bcb44581f15cb4f888b4dec8cd6d528cacb287dc1bdeeb34299b8c93`、`ce371a92e905d12cb16b5c273429ae91d6ff5485dda04bfedf002d2006856038`、`d04f71711e7749a4ff193843ae9ce852c581e55eaf29b8eec5b36c4b9c8699c2`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告劫持与高可信页面伪装引流

* **行为序列与强迫交互**：
  1. **MacSync 付费广告寄生合法 AI 域名**：用户在 Google 搜索 Mac 安装 Claude Code 教程时，点击排在官方 `anthropic.com` 之上的赞助广告链接（经 Google `aclk` 重定向及 `gclid` 追踪跳转），落入真实 `claude.ai/share/<id>` 公开共享对话页。由于内容托管在合法 HTTPS 域名下，页面无仿冒域名破绽与证书告警，且平台安全横幅直接回显攻击者预设的发布者名 `"Apple Support"`。
  2. **AmnesiaStealer 高仿开源发布页**：在 `github.aoitour[.]com` 复刻 GitHub 深色主题与 Octocat 标识，挂载 `"Verified Publisher"` 徽章提供 `"Download for macOS"` 快捷终端安装框与一键复制按钮。
  3. **ClickLock 与 Banshee 场景分流**：ClickLock 依托假 Cloudflare 人机验证页诱骗复制终端指令；Banshee 则在破解软件/钓鱼页（如仿冒 Telegram、TradingView）检测客户端 `User-Agent`，仅向 macOS 访问者放出 `.dmg` 载荷并向后台回传访客地理定位，Windows 访客则在双平台 GitHub 仓库中被分流至 Lumma Stealer。
* **真实诱骗原话 / 界面文案**：

> **【伪装官方 AI 共享安装指南（MacSync）】**
> * `"Running Claude Code on Mac"`（在 Mac 上运行 Claude Code）
> * `"Shared by Apple Support"`（由 Apple Support 共享）
> * `"This is a copy of a chat between Claude and Apple Support."`（这是 Claude 与 Apple Support 之间对话的副本。）
> * `"Get Claude Code on Mac in Minutes"`（几分钟内在 Mac 上获取 Claude Code）
> * `"1 Open Terminal"` / `"Press Command (⌘) + Space, type Terminal, then press Return."`（1 打开终端 / 按 Command (⌘) + Space，输入 Terminal，然后按回车。）
> * `"2 Run the Installation Command"` / `"Copy the command below into the Terminal window and press Return:"`（2 运行安装命令 / 将下方命令复制到终端窗口并按回车：）
> * `"leaves your personal files untouched"` / `"makes no system-level modifications without your approval."`（不会触动您的个人文件 / 未经您批准不会进行系统级修改。）
>
> **【伪造 GitHub 下载引导（AmnesiaStealer）】**
> * `"Verified Publisher"` / `"Download for macOS"` / `"Terminal installation"`（已验证发布者 / 下载 macOS 版 / 终端安装）
> * `"Enter your device password and confirm the installation."`（输入您的设备密码并确认安装。）

![阶段 1 实景（报告原图）：Google 搜索赞助广告通过 aclk 与 gclid 重定向至攻击者控制页面的引流机制图](../assets/report_screenshots/p4_cf/www-huntress-com-6e4db8c4e7_baf1aec5.png)

![阶段 1 实景（报告原图）：MacSync 滥用真实 claude.ai 共享对话伪装 Apple Support 诱导打开 Terminal 粘贴 Base64 混淆命令](../assets/report_screenshots/p4_cf/www-huntress-com-6e4db8c4e7_a45f5a92.png)

#### 阶段 2：终端管道无文件拉取与 Gatekeeper 绕过

* **行为序列与强迫交互**：
  1. 受害者将页面复制的单行命令粘贴至 `Terminal` 执行，通过 `curl` 管道交由 `zsh` 解释器直接运行远程脚本（Base64 混淆隐藏真实投递域名 `agenticsora[.]com`），或下载口令保护的压缩包（如 `dulin`）后以 `xattr` 剥离隔离属性并执行临时自签名。
  2. 因为命令由用户主动在本地终端输入执行，整条链路天然绕过 macOS Gatekeeper 下载拦截；MacSync 更进一步采用极简 `zsh` 包装器在后台静默拉取服务器端动态返回的 AppleScript 并通过 `osascript` 纯内存执行。
* **真实诱骗原话 / 界面文案**：

> **【终端伪造人机验证进度条（ClickLock 旧档记录）】**
> * `"CLOUDFLARE CAPTCHA ACCESS CONTROL"` / `"Verifying you are not a bot"` / `"Access granted. Verification complete."`（Cloudflare 验证码访问控制 / 正在验证您不是机器人 / 已授予访问权限，验证完成。）

#### 阶段 3：完全磁盘访问（FDA）诱导与强迫口令钓鱼

* **行为序列与强迫交互**：
  1. **FDA 授权逼迫与重启闭环（MacSync）**：由于受保护目录受 macOS TCC 策略管控，MacSync 先探测 `~/Library/Cookies/` 是否可读；若无权限，则弹出借用系统核心锁图标的对话框，并自动拉起系统设置“完全磁盘访问权限”面板，同时向 `~/.zshrc` 写入重启自拉取规则。受害者授权并重开终端后，恶意脚本即以已获权终端进程身份接管并清理配置、强杀原终端窗口。
  2. **死循环登录口令核验与锁屏逼迫**：
     - **MacSync**：弹出仿系统“System Preferences”隐式输入框，借 `dscl . authonly` 作为本地口令校验器循环试探，每次超时 150 秒且无有效退出出口，直至输入真实开机密码。
     - **AmnesiaStealer**：调用原生 AppKit `NSAlert`（搭配仿系统设置 Dock 图标）伪装“Installer”索要管理员密码，同样经 `dscl` 校验，输入错误即提示重试。
     - **Banshee**：通过 `osascript` 弹窗伪称需要更新系统设置以启动应用，借 `dscl` 校验并把密码回传用于后续解锁钥匙串。
     - **ClickLock（旧档记录）**：若受害者取消密码弹窗则写入 `LaunchAgent`，于下次登录以每 210 毫秒强杀 Finder、Dock、浏览器与终端的方式逼迫输入密码。
* **真实诱骗原话 / 界面文案**：

> **【伪装系统权限与设置更新弹窗（MacSync）】**
> * `"Full Disk Access required!"` / `"Please allow access and reopen the Terminal"`（需要完全磁盘访问权限！ / 请允许访问并重新打开终端）
> * `"You should update the settings to launch the application"`（您应更新设置以启动该应用程序）
>
> **【仿原生安装器口令弹窗（AmnesiaStealer）】**
> * `"Installer"` / `"Installer wants to make changes. Enter your password to allow this."`（安装程序 / 安装程序想要进行更改。请输入您的密码以允许此操作。）
> * `"Incorrect password. Please try again."`（密码不正确，请重试。）
>
> **【伪装系统设置更新及假不兼容报错弹窗（Banshee）】**
> * `"To launch the application, you need to update the system settings \n\nPlease enter your password."`（要启动该应用程序，您需要更新系统设置。请输入您的密码。）
> * `"This system does not support running this application."`（当前系统不支持运行此应用程序。）

![阶段 3 实景（报告原图）：MacSync 六阶段攻击全链路架构（从终端单行加载器、动态 AppleScript 窃密、Mach-O RAT 驻留到 TCC 录屏助手与钱包投毒）](../assets/report_screenshots/p4_cf/www-huntress-com-6e4db8c4e7_40526ba4.png)

#### 阶段 4：系统资产收割与静默屏幕录制权限窃取

* **行为序列与强迫交互**：
  1. **敏感数据全面收集**：各家族借助已获取的开机密码解锁 `login.keychain-db` 并提取 Chromium 系浏览器 `Safe Storage` 密钥，打包窃取浏览器 Cookie、保存凭据、数十种加密钱包扩展、桌面冷钱包应用数据、Telegram `tdata` 会话、Apple Notes 数据库、SSH/云凭证与桌面/文档区特定后缀文件（`AmnesiaStealer` 在 macOS 26+ 无法读取旧密钥时甚至会直接覆盖重写 Chrome Safe Storage 密钥以便后续解密新凭据）。
  2. **TCC 录屏权限名称伪装（MacSync）**：驻留后台的 Mach-O RAT 额外释放独立自签名的 84 KB 助手应用，将其包名伪装为 `com.apple.<8hex>.capture`、显示名称设为 `"Screen Recording"` 并调用 `CGRequestScreenCaptureAccess()`，使系统级 TCC 授权框直接呈现看似系统原生组件在申请录屏，授权后静默调用 `/usr/sbin/screencapture` 截屏回传。
* **真实诱骗原话 / 界面文案**：

> **【系统 TCC 弹窗借名欺骗（MacSync）】**
> * `"'Screen Recording' would like to record this computer's screen."`（“屏幕录制”想要录制此电脑的屏幕。）

#### 阶段 5：本地持久化、远控接管与加密钱包助记词钓鱼

* **行为序列与强迫交互**：
  1. **持久化驻留与隐匿远控**：MacSync 释放静态链接 OpenSSL 的原生 C++ 通用二进制 Mach-O RAT，通过 `LaunchAgent`（优先冒充主机已有的 Google Keystone、Adobe、Microsoft AutoUpdate、Dropbox 等合法更新器标签）维持开机自启并经 TLS 8443 端口的 WebSocket 提供交互式 Shell；AmnesiaStealer 则伪装 Apple 崩溃报告守护进程驻留，并在收到 `remote_stream` 指令后拉取 `stream_module` 克隆受害者浏览器配置、无头启动并以 Chrome DevTools Protocol（CDP）进行 3fps 实时隐蔽操控与明文 Cookie 导出。
  2. **本地钱包应用木马化与 24 词助记词收割（MacSync）**：若检测到本地安装 `Ledger Wallet`、`Ledger Live` 或 `Trezor Suite`，攻击脚本将应用目录暂移重签后替换主 `app.asar` 与 `Info.plist`（Trezor 版本额外修改主进程允许源列表以放行外传请求）。受害者下次正常打开钱包数秒后，窗口被强制跳转至伪造的三步或五步恢复向导页，诱使输入 24 词 BIP39 助记词并回传攻击者域名，提交后随即跳转回真实钱包主界面掩人耳目。
* **真实诱骗原话 / 界面文案**：

> **【篡改钱包内置助记词钓鱼页（MacSync - Ledger / Trezor）】**
> * Ledger 假更新报错及表单：`"Something went wrong"` / `"Enter your recovery phrase"`（出现错误 / 请输入您的恢复短语）
> * Trezor 假恢复进度与表单：`"Connecting to device"` → `"Validating seed phrase"` → `"Restoring wallet data"` → `"Almost there"` / `"Enter your recovery seed"`（正在连接设备 → 验证种子短语 → 恢复钱包数据 → 即将完成 / 请输入您的恢复种子）

---

### 真实样本静态逆向与代码对抗特征

* **高隐蔽服务端逻辑与多构建混淆（MacSync）**：外层 `zsh` 加载器每次构建随机生成变量名与 heredoc 分隔符，且仅作为薄包装器向受 `api-key` 保护的 `/dynamic` 接口请求约 46 KB 的明文 AppleScript（源码含俄语调试注释与 `AMOS` 谱系特征），不在本地留存核心窃密脚本；其 C++ RAT 采用全静态链接（内置 OpenSSL 3.6.2 与 Brotli）以直接连接裸 IP 并忽略 TLS 证书校验，同时通过 `0xAA` 单字节 XOR 隐藏备用投递域名。
* **借用苹果自有算法与版本分支对抗（Banshee / AmnesiaStealer）**：
  * **Banshee**：盗用 macOS XProtect Remediator 二进制内部的异或位移字符串解密算法对命令、路径和 C2 配置加密，配合双 `fork()` 与 `setsid()` 脱离终端调试器并关闭标准输入输出，成功规避 VirusTotal 检测逾两个月；Finder 文件复制前静默静音并在异常时循环调用 `tccutil reset AppleEvents`。
  * **AmnesiaStealer**：基于 Rust 构建并内嵌 `4mn3s1a_2o26!xK` 密钥解密 4,064 字节配置块及内嵌 AppleScript；其代码针对系统版本分流（`macOS 26+` 明确记录常规读取、Finder 复制与旧版 `mount_apfs` / `TCC.db` 注入已受内核拦截失效，转而采取破坏性重写 Safe Storage 密钥与基于 CDP 的无头浏览器实时会话劫持）。
* **核心检测与防御锚点**（覆盖执行、防御规避与凭据访问三大高阶战术面）：重点监控终端进程执行带 Base64 解码的 `curl` 管道脚本与异常 `~/.zshrc` 改动；拦截非苹果签名进程频繁调用 `dscl . authonly` 校验口令或删除重写钥匙串 `Safe Storage` 条目；核查 `~/Library/LaunchAgents` 及 `/Applications` 下采用临时自签名（无合法 TeamID）、应用名冒用 `com.apple.*` / `"Screen Recording"` 或与 `ElectronAsarIntegrity` 哈希不匹配的异常应用与无头调试实例。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Huntress: Reverse Engineering MacSync Stealer and RAT (2026-07-29)](https://www.huntress.com/blog/macsync-stealer-rat-reverse-engineering)
  * [Group-IB: ClickLock Stealer - Paste Once, Lose Everything (2026-07-16)](https://www.group-ib.com/blog/clicklock-stealer-macos-malware)
  * [Jamf Threat Labs: AmnesiaStealer macOS ClickFix (2026-08-13)](https://www.jamf.com/blog/amnesia-stealer-macos-infostealer-clickfix)
  * [Check Point: Banshee macOS Stealer (2025-01-09)](https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect)
