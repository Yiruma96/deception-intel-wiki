# [事件] AmnesiaStealer弃用脚本改用原生AppKit自绘系统安装器密码窗绕过监控窃密案

* **攻击类型**：macOS 多阶段信息窃密与实时浏览器会话劫持（ClickFix 仿冒 GitHub 终端安装诱骗 / 原生 AppKit `NSAlert` 伪系统安装器密码框欺骗 / 钥匙串与 Chromium 凭据窃取 / 破坏性 Safe Storage 密钥重写 / 无头克隆浏览器实时远控 `stream_module`）
* **活跃时间与地区**：2026 年 8 月首次公开披露（Jamf Threat Labs 于 2026 年 8 月 13 日发布技术分析，Moonlock 于 2026 年 8 月 21 日跟进报道；同款仿冒 GitHub ClickFix 页面模板在此前约 6 个月内已被 Atomic/AMOS、MacSync 等多款 macOS 窃密木马共用）· 面向全球 macOS 用户与企业开发者（木马启动后通过外部 IP 地理定位接口主动上报受害者公网 IP、ASN/ISP、城市及经纬度，恶意无头浏览器亦针对企业 AWS 控制台、Slack、HR 系统及全部加密货币钱包扩展构成威胁）。
* **涉事软件与样本**：
  * **恶意家族与运营背景**：`AmnesiaStealer`（后端控制面板名为 `Amnesia Panel`，呈 MaaS 运营形态，控制面板登录失败返回俄语报错 `Неверный логин или пароль`）
  * **仿冒站点与 C2 基础设施**：
    * 仿冒下载页：`hxxps://github.aoitour[.]com`（高仿 GitHub 深色主题页面，挂有伪造 `"Verified Publisher"` 徽章与 `"Download for macOS"` 标题，页脚嵌入真实 GitHub 条款与隐私链接以增强可信度）
    * C2 与载荷分发主机：`hxxps://debug.allllowef[.]space`（同域承载 `Amnesia Panel` 登录页、载荷接口 `/d/command?t=<token>&b=se`、注册接口 `/api/bot/join`、指令轮询 `/api/bot/actions?build_id=se&bot_id=<id>` 及回传接口 `/send/`；另有 2 个解析至同一 IP 的根域名沿用相同 `/d/command?t=<token>&b=<build>` 路径）
  * **多阶段样本与关键标识符**：
    * Stage 0 静默加载脚本：从 `/d/command` 拉取密码 `dulin` 加密的 ZIP 压缩包至 `/tmp/`，解压出 `macos-hybrid-stealer` 或 `macos-hybrid-stealer-universal`，重命名为隐藏伪苹果文件 `/tmp/.com.apple.dt.<5位随机数>`（如 `/tmp/.com.apple.dt.88811`、`/tmp/.com.apple.dt.80347`）
    * Stage 1 主载荷（Rust 通用 FAT Mach-O）：SHA-256 `de5748aac4a4d4cb48cf050652679e6bc49eda33d9ffaa0d280b578122fab55a`（保留 `/Users/admin/.cargo/` 构建路径与 `[HYBRID_DEBUG]` 调试日志，构建标识 `BUILD_ID=se`、`v3_shell_chrome`，XOR 密钥 `4mn3s1a_2o26!xK`，认证头 `X-API-Key: 86770e8759abf2dad9ae85f5e11a25e9`）
    * Stage 2 浏览器流控模块 `stream_module`（Rust 通用 FAT Mach-O）：SHA-256 `e853748ca8f9a5a9168263617409a9039ab09f4ffc7d860374c1e3b0b67b31a5`（由 `remote_stream` 指令免鉴权 GET 拉取）
  * **高危行为与目标范围**：`sudo -S` 提权、解锁并复制 `login.keychain-db` 与数据保护钥匙串（`keychain-2.db`、`user.kb`）、尝试 APFS 本地快照挂载与 `TCC.db` 全盘访问注入、破坏性重写 Chrome Safe Storage 钥匙串项（Team ID `EQHXZ8M8AV`）、注册伪装 Apple 崩溃报告的 root `LaunchDaemon`（`/tmp/starter`）；目标覆盖 **16 款** Chromium 浏览器（Chrome、Brave、Arc、Edge 等）、**7 款**浏览器实时无头劫持、Apple Notes、Telegram `tdata` 及全量浏览器加密钱包扩展。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO 投毒引流与仿冒 GitHub ClickFix 终端诱骗

* **行为序列与强迫交互**：
  1. 受害者在搜索 Mac 故障排查、游戏/流媒体工具或其他软件资源时，通过 SEO 投毒、恶意广告、邮件、社交平台或社区链接被引导至高仿 GitHub 下载页面 `hxxps://github.aoitour[.]com`。
  2. 页面复刻 GitHub 深色 UI、Octocat 图标并标注 `"Verified Publisher"`，在 `"Download for macOS"` 下方不提供 `.dmg`/`.pkg` 安装包，而是展示 `"Terminal installation"` 区块，声称“高级用户可通过单条终端命令完成安装”，并提供一键 **Copy** 按钮与图文步骤（按 `Command (⌘) + Space` 打开 Spotlight → 输入 `"Terminal"` 回车 → 粘贴命令并回车 → 输入设备密码确认安装）。
  3. 受害者点击 Copy 复制的 Base64 编码命令实为向 `hxxps://debug.allllowef[.]space/d/command?t=<token>&b=se` 发起静默拉取并交由 `bash` 执行的 ClickFix 载荷。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 GitHub 下载页 ClickFix 引导文案】**
> * `"Download for macOS"` / `"Verified Publisher"`（“macOS 版下载” / “已验证发布者”）
> * `"Terminal installation"` / `"Advanced users can perform installation with a single terminal command."`（“终端安装” / “高级用户可通过单条终端命令完成安装。”）
> * `"How to open Terminal on Mac: 1. Press Command (⌘) + Space to open Spotlight Search. 2. Type \"Terminal\" and press Return to launch it. 3. Once the Terminal window is open, you can proceed with the steps below."`（“如何在 Mac 上打开终端：1. 按 Command (⌘) + Space 打开聚焦搜索。2. 输入 "Terminal" 并按回车启动。3. 终端窗口打开后，按下方步骤继续。”）
> * `"Installation via Terminal command: 1. Copy the installation command above. 2. Open the terminal on your device and paste the command, then press the \"Return\" button. 3. Enter your device password and confirm the installation."`（“通过终端命令安装：1. 复制上方安装命令。2. 打开设备上的终端并粘贴命令，然后按 "Return" 键。3. 输入您的设备密码并确认安装。”）

![阶段 1 实景（报告原图）：仿冒 GitHub 页面 github.aoitour.com 展示 Verified Publisher 徽章、Base64 命令一键 Copy 按钮及三步终端执行与输密引导](../../../../assets/report_screenshots/p1_perm/www-jamf-com-e21f1168bd_28b2a551.png)

#### 阶段 2：静默自删加载与原生 AppKit 伪系统安装器骗密

* **行为序列与强迫交互**：
  1. Stage 0 脚本自动运行并自删：下载密码为 `dulin` 的 ZIP 包至 `/tmp/` 以绕过网关内联解包查杀，释放载荷并重命名为 `/tmp/.com.apple.dt.<随机数字>`，依次执行 `chmod +x`、`codesign --force --deep --sign -`（Ad-hoc 签名）及 `xattr -cr` 剥离隔离属性后通过 `nohup` 后台启动。
  2. Stage 1 启动后再次对自身执行 `xattr -d com.apple.quarantine` 并通过 `pgrep` 确保单实例运行，随后采集系统版本、平台 UUID、序列号、已安装应用列表及公网 IP 地理位置并写入 `system_info.json`。
  3. 与传统 Mac 窃密木马依赖易被监控的 `osascript` `display dialog` 不同，AmnesiaStealer 在**主队列直接调用原生 AppKit `NSAlert`** 弹窗（仅当原生框失败时才回退至 `/tmp/tempAppleScript.scpt`），同时在程序坞（Dock）呈现高仿“系统设置（System Settings）”图标，弹出 `"Installer"` 认证框诱骗用户输入开机登录密码。
  4. 木马实时调用 `dscl` 在本地校验密码真伪：若输入错误，弹窗提示 `"Incorrect password. Please try again."` 强迫用户重试直至正确；一旦校验通过，密码立即被明文写入暂存目录 `pwd` 与用户主目录 `~/.pwd`，并送入 `sudo -S` 及 `security unlock-keychain -p` 链条。
* **真实诱骗原话 / 界面文案**：

> **【原生 AppKit NSAlert 伪造系统安装器弹窗文案】**
> * 弹窗标题：`"Installer"`（“安装器”）
> * 弹窗正文：`"Installer wants to make changes. Enter your password to allow this."`（“安装器想要进行更改。请输入您的密码以允许此操作。”）
> * 校验失败重试提示：`"Incorrect password. Please try again."`（“密码不正确。请重试。”）

![阶段 2 实景（报告原图）：终端执行 Base64 加载命令输出 appending output to nohup.out 后，桌面弹出原生 AppKit Installer 密码请求窗且程序坞呈现高仿系统设置图标](../../../../assets/report_screenshots/p1_perm/www-jamf-com-e21f1168bd_8544b993.png)

#### 阶段 3：钥匙串解锁、苹果备忘录静默收集与 TCC 绕过尝试

* **行为序列与强迫交互**：
  1. 恶意软件使用窃取的密码执行 `security unlock-keychain -p <password> ~/Library/Keychains/login.keychain-db`，并调用已弃用 API `SecKeychainSetUserInteractionAllowed(false)` 抑制系统二次交互提示，直接复制 `login.keychain-db`、`keychain-2.db`（含 `-wal`/`-shm`）及 `user.kb`。
  2. 借助内嵌加密 AppleScript 或 `sudo -S cat` 窃取 Apple Notes（`NoteStore.sqlite` 及 `-wal`/`-shm`）、Telegram `tdata/key_datas` 与账号目录，以及 `~/Desktop`、`~/Documents`、`~/Downloads` 下 `txt`、`pdf`、`rtf`、`doc`、`wallet`、`key`、`jpg`、`png`、`csv` 文件；在运行 AppleScript 通过 Finder `duplicate` 采集受限文件前先执行系统静音，完成后恢复音量以防复制音效暴露。
  3. 针对 16 款 Chromium 浏览器（Chrome、Brave、Arc、Edge 等）的 `Default` 与 `Profile 1–3` 复制 `Cookies`、`Login Data`、`Web Data`、`History`、`Bookmarks`、`Local State`、`Preferences` 与 `Extensions`；不再硬编码加密钱包扩展 ID，而是遍历 `Local Extension Settings`、`Extensions` 与 `IndexedDB` 通配收割全部钱包扩展。
  4. **破坏性 Safe Storage 密钥重写（macOS 26+ 回退分支）**：当无法从钥匙串恢复浏览器主密钥时，木马记录日志并执行破坏性 `security` 命令行操作——删除原 Chrome Safe Storage 条目并重写为攻击者已知的硬编码密码 `pqz8N3vKxRmY2aLcQ`（绑定 Google Team ID `EQHXZ8M8AV`），使受害者原有密码失效但后续新保存的凭据均可被攻击者离线解密。
  5. 针对 Safari Cookie 与全盘访问权限（FDA），木马按四级阶梯尝试并在 macOS 26 上直接跳转利用修补后的 `CVE-2020-9771`（`tmutil` + `mount_apfs -o nobrowse`）与 `sqlite3` 向 `TCC.db` 注入自身及 `/bin/cat` 授权并重启 `tccd`（在未授权的 macOS 26 宿主机上该两项绕过均因内核保护失败，仅当木马运行在已获 FDA 的终端下才可读取快照）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增用户交互诱骗文案。

#### 阶段 4：加密打包外泄、LaunchDaemon 驻留与隐藏无头浏览器实时劫持

* **行为序列与强迫交互**：
  1. Stage 1 在 `/tmp/<25位随机字符>` 构建分层暂存目录（`Browsers`、`Passwords`、`Wallets`、`Notes`、`Telegram`、`FileGrabber`、`Diagnostics` 及 `pwd`），使用 `ditto` 归档并通过配置中的 `ENCRYPTION_KEY`（AES/HMAC）加密上传至 `/send/`；随后通过 `/tmp/starter` 部署伪装 Apple 崩溃报告器的 root `LaunchDaemon` 维持持久化，并清理历史记录与自身二进制痕迹。
  2. 当控制端向受害主机下发 `remote_stream` 指令时，Stage 1 从 C2 拉取并携带 `STREAM_PAYLOAD` 环境变量启动 Stage 2（`stream_module`）。
  3. `stream_module` 将受害者 Chrome/Brave/Edge/Arc/Opera/Vivaldi/Chromium 的登录态配置文件（含 `Cookies`、`Login Data`、`Local Storage`、`IndexedDB`、`Local State` 等）完整克隆至 `~/.local/share/.stream/profiles/<browser>`，随后以 `--headless=old` 启动真实浏览器进程，并通过 `Page.addScriptToEvaluateOnNewDocument` 注入反自动化指纹脚本。
  4. 由于无头浏览器运行于克隆副本之上，**受害者前台可见浏览器毫无异样**；攻击者通过双向 WebSocket 与 Chrome DevTools Protocol（CDP）以约 3fps 实时接收屏幕流并注入鼠标、键盘、滚动与标签页操作，或直接调用 `Network.getAllCookies` 导出已解密的 Netscape 明文 Cookie，实现绕过密码、2FA/MFA 与静态风控的实时账户及企业控制台（AWS、Slack、HR 等）接管。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的额外弹窗文案（无头克隆浏览器全程在后台隐蔽运行）。

---


![阶段 2 实景（报告原图）：仿冒 GitHub 下载页的 ClickFix 终端指引、zsh 执行界面及伪造 Installer 原生系统密码弹窗](../../../../assets/report_screenshots/p1_perm/thehackernews-com-ecaa9c9f8d_a309d836.png)

### 真实样本静态逆向与代码对抗特征

* **解密配置与 Builder 架构**：
  * Stage 1 内含 4,064 字节加密配置块与第二个 AppleScript 加密块，均使用 15 字节循环 XOR 密钥 `4mn3s1a_2o26!xK` 解密，配置按 `KEY\0VALUE\0` 线性布局并预留剪贴板劫持（Clipper）字段（含 10 类加密货币地址，分析样本中置空未启用）。
* **AppleScript 静默采集与 TCC 规避策略**：
  * 采集前先执行系统输出静音避免 Finder `duplicate` 触发提示音，结束时调用 `set volume without output muted` 恢复；先用 `cat` / `cp` 静默抓取 Apple Notes 与 Telegram `tdata`（显式跳过 `emoji`、`emodji`、`user_data`），再退回 `tell application "Finder"` 复制 Safari 数据、12 MB 上限内的 Notes 附件及硬件 UUID 对应的钥匙串目录。
* **关键对抗与远程控制技术细节**：
  * **破坏性 Safe Storage 重写**：在 macOS 26+ 密钥恢复失败时触发 `provision fallback (destructive)`，通过 `security` CLI 写入硬编码密码 `pqz8N3vKxRmY2aLcQ` 与 Google Team ID `EQHXZ8M8AV`，企图使 Stage 2 与控制端能同步解密后续浏览器 Cookie。
  * **双 WebSocket CDP 流控协议**：`stream_module` 连接控制端 `ws://<relay-host>/ws/stream/<build_id>?t=<token>` 并发送 `{"type":"register","build_id":"…","browser":"…"}`；控制指令采用内嵌标签 JSON（`navigate`、`mouse_click`、`export_cookies` 等），本地经 `webSocketDebuggerUrl` 驱动无头浏览器执行 CDP 调用（`Network.getAllCookies` / `Network.setCookies` / `Page.addScriptToEvaluateOnNewDocument`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AmnesiaStealer: a multi-stage Rust-based macOS infostealer that hijacks Chromium browsers - Jamf Threat Labs](https://www.jamf.com/blog/amnesia-stealer-macos-infostealer-clickfix)
  * [New Mac malware AmnesiaStealer hijacks Chromium browsers - Moonlock](https://moonlock.com/amnesiastealer-hijacks-chromium-browsers)
* [AmnesiaStealer Hijacks Chromium Sessions to Give Attackers Live Browser Control on macOS - The Hacker News](https://thehackernews.com/2026/08/amnesiastealer-hijacks-chromium.html)
* [AmnesiaStealer Rust macOS Malware: Counterfeit GitHub Terminal Lure, TCC Bypasses, Safe Storage Overwrite & Headless Browser Hijack - SecurityWeek](https://www.securityweek.com/amnesiastealer-macos-malware-steals-data-controls-browser-sessions)
* 本地真实样本总库归档（SHA-256 `e853748ca8f9a5a9168263617409a9039ab09f4ffc7d860374c1e3b0b67b31a5`）：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/Unknown_e853748ca8f9a5a9168263617409a9039ab09f4ffc7d860374c1e3b0b67b31a5.zip`
