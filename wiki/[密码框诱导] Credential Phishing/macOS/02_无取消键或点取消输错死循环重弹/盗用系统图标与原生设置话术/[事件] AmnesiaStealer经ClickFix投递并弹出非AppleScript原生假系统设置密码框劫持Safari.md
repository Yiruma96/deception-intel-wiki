# [事件] AmnesiaStealer经ClickFix投递并弹出非AppleScript原生假系统设置密码框劫持Safari

* **攻击类型**：ClickFix 终端命令诱骗投递（Fake GitHub Download）与 macOS 多阶段 Rust 窃密木马（原生 `NSAlert` 假系统密码框 + 版本自适应 TCC 绕过 + 基于 Chrome DevTools Protocol 的无头浏览器实时会话劫持）。
* **活跃时间与地区**：`2026-08`（由 Jamf Threat Labs 研究员 Thijs Xhaflaire 于 `2026-08-13` 公开披露），面向全球 macOS 用户传播；攻击链路使用与 Atomic（AMOS）、MacSync 同源的仿冒 GitHub ClickFix 分发模板，并在实网测试中覆盖至 `macOS 26` 环境。
* **涉事软件与样本**：
  * **恶意家族**：`AmnesiaStealer`（因配置密钥与 C2 登录后台命名为 **Amnesia Panel** 而得名）。
  * **伪装平台与载体**：仿冒 GitHub 下载页（`hxxps://github[.]aoitour[.]com`，含 Octocat 图标、`"Verified Publisher"` 徽章与 `"Download for macOS"` 标题）、Stage 1 伪装苹果开发工具路径 `/tmp/.com.apple.dt.<随机数>`、仿冒 `System Settings`（系统设置）Dock 图标与原生 `"Installer"` 密码授权框、仿冒苹果崩溃报告服务的 Root `LaunchDaemon`。
  * **C2 基础设施与加密配置**：
    * 投递与控制域名：`github[.]aoitour[.]com`、`debug[.]allllowef[.]space`（含俄语报错 `"Неверный логин или пароль"` 的 `Amnesia Panel` 后台；下载路由 `/d/command?t=<token>&b=se`；上线注册 `/api/bot/join`；指令轮询 `/api/bot/actions?build_id=se&bot_id=<id>`；数据回传 `/send/`；WebSocket 远控通道 `ws://<relay-host>/ws/stream/<build_id>?t=<token>`）。
    * 认证与解密凭证：HTTP 请求头 `X-API-Key: 86770e8759abf2dad9ae85f5e11a25e9`；内嵌 4,064 字节配置与 AppleScript 的重复异或密钥 `4mn3s1a_2o26!xK`；Stage 0 压缩包解压密码 `dulin`。
  * **高危权限与窃密目标**：借诱骗口令执行 `dscl`、`sudo -S`、`security unlock-keychain -p`、`tmutil`、`mount_apfs`、`sqlite3`；覆盖 `16` 款 Chromium 系浏览器（Chrome、Brave、Arc、Edge、Opera、Vivaldi、Chromium 等）、`Safari`、`Apple Notes`、`Telegram`、macOS 钥匙串（`login.keychain-db`、`keychain-2.db`、`user.kb`）、加密钱包扩展及桌面/文稿/下载目录文档。
  * **关联哈希与本地归档样本**：
    * Stage 1 主载荷（`macos-hybrid-stealer`，通用 FAT Mach-O，体积 `5,088,944` 字节）SHA-256：`de5748aac4a4d4cb48cf050652679e6bc49eda33d9ffaa0d280b578122fab55a`
    * Stage 2 流控载荷（`stream_module`，通用 FAT Mach-O，体积 `5,385,088` 字节）SHA-256：`e853748ca8f9a5a9168263617409a9039ab09f4ffc7d860374c1e3b0b67b31a5`
    * 本地归档 ZIP 包（`AmnesiaStealer.zip`，体积 `5,827,962` 字节，内含 `AmnesiaStealer/macos-hybrid-stealer`、`AmnesiaStealer/stream_module` 与 `AmnesiaStealer/readme.txt`）SHA-256：`5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92`
    * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmnesiaStealer_5cabc30fd1bd2f90.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高仿 GitHub 下载页借 ClickFix 话术诱导用户在终端粘贴执行命令

* **行为序列与强迫交互**：
  1. 受害者访问高仿 GitHub 暗色主题落地页 `hxxps://github[.]aoitour[.]com`，页面顶部印有 GitHub Octocat 标志、`"Download for macOS"` 标题与 `"Verified Publisher"` 认证徽章，营造开源官方发布页的可信外观。
  2. 页面不提供常规 `.dmg` 或 `.pkg` 安装包下载按钮，而是设置一个 `"Terminal installation"` 区块，将其包装成面向高级用户的便捷单行安装方式，并提供绿色一键 `Copy` 按钮。
  3. 按钮下方分步列出详尽操作引导：先按 `Command (⌘) + Space` 唤起 Spotlight 搜索输入 `Terminal` 回车打开终端，再粘贴命令行按 `Return` 执行，并提前铺垫第 3 步“输入设备密码以确认安装”。点击 `Copy` 复制的是一段 Base64 编码命令（`echo "..." | base64 -d | bash`），解码后指向 `debug[.]allllowef[.]space/d/command?t=<token>&b=se`。
* **真实诱骗原话 / 界面文案**：

> **【高仿 GitHub ClickFix 落地页界面原文（英语原文与直译）】**
> * 页头标题与徽章：`Download for macOS` ｜ `Verified Publisher`（macOS 版下载 ｜ 已认证发布者）
> * 区块标题与说明：`Terminal installation` / `Advanced users can perform installation with a single terminal command.`（终端安装 / 高级用户可通过单条终端命令执行安装。）
> * 打开终端指引（`How to open Terminal on Mac`）：
>   * `1. Press Command (⌘) + Space to open Spotlight Search.`（1. 按 Command (⌘) + Space 打开聚焦搜索。）
>   * `2. Type "Terminal" and press Return to launch it.`（2. 输入 "Terminal" 并按回车键启动。）
>   * `3. Once the Terminal window is open, you can proceed with the steps below.`（3. 终端窗口打开后，即可继续执行以下步骤。）
> * 命令安装指引（`Installation via Terminal command`）：
>   * `1. Copy the installation command above.`（1. 复制上方的安装命令。）
>   * `2. Open the terminal on your device and paste the command, then press the "Return" button.`（2. 打开设备上的终端并粘贴命令，然后按“Return”键。）
>   * `3. Enter your device password and confirm the installation.`（3. 输入您的设备密码并确认安装。）

![阶段 1 实景（报告原图）：伪造 GitHub 的 macOS ClickFix 下载页（github.aoitour.com），诱导用户在终端粘贴 Base64 安装命令并提示随后输入设备密码（Jamf Threat Labs）](../../../../assets/report_screenshots/p2_cred/www-jamf-com-e21f1168bd_28b2a551.png)

#### 阶段 2：静默下载加密 ZIP、剥离隔离标记并以 Apple 隐身路径拉起 Stage 1

* **行为序列与强迫交互**：
  1. 受害者在终端粘贴并回车执行后，Stage 0 Shell 脚本从 `/d/command` 下载由硬编码密码 `dulin` 加密的 ZIP 压缩包至 `/tmp/`（文件名与路径中嵌入每次请求随机生成的数字编号，如 `88811`），借密码压缩规避网络网关静态拆包查杀。
  2. 脚本解压出 `macos-hybrid-stealer`（或 `macos-hybrid-stealer-universal`），将其重命名为 `/tmp/.com.apple.dt.<随机数>` 伪装为苹果开发者工具隐藏文件。
  3. 脚本依次执行 `chmod +x`、`codesign --force --deep --sign -`（ad-hoc 临时自签名）及 `xattr -cr` 剥离 Gatekeeper 隔离标记，通过 `nohup` 后台拉起 Stage 1 并自删除投递脚本。
  4. Stage 1 启动后再次对自身执行 `xattr -d com.apple.quarantine` 并以 `pgrep` 确保单实例运行，随后调用 `sw_vers -productVersion`、`whoami`、`ioreg -rd1 -c IOPlatformExpertDevice`、`system_profiler`、`ls -1 /Applications` 及外部 IP 地理定位接口采集主机画像（写入 `system_info.json` 与 `installed_apps.txt`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段终端面向用户的交互文字（终端仅显示系统输出 `appending output to nohup.out`）。

#### 阶段 3：弃用 `osascript`，渲染原生 `NSAlert` 假“Installer”密码框并搭配仿冒系统设置 Dock 图标

* **行为序列与强迫交互**：
  1. 不同于常见商品化 macOS 窃密器调用命令行 `osascript display dialog` 的做法（易触发专门针对脚本弹窗的端侧规则），`AmnesiaStealer` 由 Rust 编写的 Stage 1 主程序将弹窗任务派发至主线程，直接调用原生 AppKit `NSAlert` 绘制系统级风格弹窗（仅在原生弹窗失败时才回退写入 `/tmp/tempAppleScript.scpt` 调用 `osascript`）。
  2. 弹窗标题 `"Installer"` 与提示正文 `"Installer wants to make changes. Enter your password to allow this."` 均从加密配置动态解密读出，界面为 macOS 原生模态框搭配黄色感叹号警告图标、单行密码输入框与蓝色 `Continue` 按钮；与此同时，程序坞（Dock）右侧同步弹出一个高度仿冒 `System Settings`（系统设置）齿轮外观的应用图标，强化系统官方身份错觉。
  3. 受害者键入开机密码后，木马立即调用 `dscl` 在本地校验口令真实性；若密码为空或输入错误，弹窗立即提示 `"Incorrect password. Please try again."` 并循环重弹直至套取正确口令。
  4. 口令一经验证通过，木马不仅将其明文写入暂存目录的 `pwd` 文件与用户主目录的 `~/.pwd`，还随即管道传入 `sudo -S` 与 `security unlock-keychain -p` 用于后续提权和解锁钥匙串。
* **真实诱骗原话 / 界面文案**：

> **【原生 `NSAlert` 假安装器密码框原文（英语原文与直译）】**
> * 弹窗标题：`Installer`（安装程序）
> * 提示正文：`Installer wants to make changes. Enter your password to allow this.`（安装程序想要进行更改。请输入您的密码以允许此操作。）
> * 输入框占位符与按钮：`Password`（密码） / `Continue`（继续）
> * 验密失败重弹提示：`Incorrect password. Please try again.`（密码不正确，请重试。）

![阶段 3 实景（报告原图）：终端执行 Base64 脚本后弹出的原生 NSAlert 假系统密码窗“Installer wants to make changes”，底部 Dock 栏同步显示仿冒系统设置图标（Jamf Threat Labs）](../../../../assets/report_screenshots/p2_cred/www-jamf-com-e21f1168bd_8544b993.png)

#### 阶段 4：钥匙串解锁、版本自适应 TCC 绕过尝试与浏览器 Safe Storage 密钥破坏性重写

* **行为序列与强迫交互**：
  1. **钥匙串与备忘录/文档收割**：利用窃得的密码执行 `security unlock-keychain -p <password> ~/Library/Keychains/login.keychain-db` 并调用已废弃 API `SecKeychainSetUserInteractionAllowed(false)` 抑制系统二次确认弹窗，直接复制 `login.keychain-db`、`keychain-2.db` 与 `user.kb`；使用 `echo '<password>' | sudo -S cat` 读取 Apple Notes（`NoteStore.sqlite*`），并在 `~/Desktop`、`~/Documents`、`~/Downloads` 按扩展名（`txt`、`pdf`、`rtf`、`doc`、`wallet`、`key`、`jpg`、`png`、`csv`）批量扫盘。
  2. **Chromium 浏览器及加密钱包扫描与“破坏性密钥回写”**：遍历 Chrome、Brave、Arc、Edge 等 `16` 款 Chromium 浏览器（覆盖 `Default` 及 `Profile 1–3`）的 `Cookies`、`Login Data`、`Web Data`、`History`、`Local State` 等数据库与钱包扩展目录。在 `macOS 26+` 上若无法从钥匙串提取到某浏览器 Safe Storage 主密钥，程序触发日志标记 `provision fallback (destructive)` 的破坏性回退逻辑——通过 `security` 命令行删除并重写该钥匙串条目为攻击者硬编码密码 `pqz8N3vKxRmY2aLcQ`（绑定 Google Team ID `EQHXZ8M8AV` 保持 ACL 分区列表有效以防弹窗），使后续所有新加密的浏览器凭据均可被攻击者解密。
  3. **内嵌加密 AppleScript 辅助静音窃密**：样本第二段 XOR 加密载荷解密为一段 AppleScript，先将主机静音（结束时恢复音量）以屏蔽 Finder 复制文件发出的提示音，先用 `cat`/`cp` 静默读取 Apple Notes 与 Telegram（`tdata/key_datas` 及尾缀为 `s` 的账号目录），再调用 `tell application "Finder"` 的 `duplicate` 借 Finder 权限读取 Safari Cookies、`Form Values`、12 MB 上限内的 Notes 附件以及 `~/Library/Keychains/<硬件UUID>`。
  4. **面向 Safari Cookie 的四级版本阶梯与已修补 TCC 绕过**：针对 Safari Cookies，Stage 1 按 macOS 版本实施四级梯次尝试（直接读取 → `osascript` Finder 复制 → `sudo cat` → APFS 本地快照）。在 `macOS 26` 上前三级均被门控跳过，直接调用 `tmutil` 与 `mount_apfs -o nobrowse`（复用 `CVE-2020-9771` 思路挂载至 `/tmp/.snap_read` 与 `/tmp/.snap_tcc`），并试图用 `sqlite3` 向 `TCC.db` 插入自身及 `/bin/cat` 的全盘访问授权（`Full Disk Access`）后 `sudo -S killall tccd`；由于苹果早已在系统层面修复相关漏洞（要求调用方自身持有 FDA 才可读取快照数据），在普通权限下两项绕过在 `macOS 26` 均告失败，仅当木马运行在已获授 FDA 的终端内时方可生效。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面文字（全过程在后台静默执行）。

#### 阶段 5：归档回传、伪装持久化与 `stream_module` 远程无头浏览器实时劫持

* **行为序列与强迫交互**：
  1. **打包外传与反取证清理**：收集产物统一归入 `/tmp/<25位随机字符>` 目录下的 `Browsers`、`Passwords`、`Wallets`、`Notes`、`Telegram`、`FileGrabber` 等子目录，连同明文 `pwd` 与调试日志由 `ditto` 打包，携带 `X-API-Key: 86770e8759abf2dad9ae85f5e11a25e9` 上传至 `/send/`；同时写入 `/tmp/starter` 安装伪装为苹果崩溃报告代理的 Root `LaunchDaemon` 维持持久化，最后清空 shell 历史（`history -c`）并自删除。
  2. **按指令拉起 Stage 2 `stream_module` 实时劫持已登录会话**：当 C2 在 `/api/bot/actions` 下发 `remote_stream` 指令后，Stage 1 无鉴权 GET 拉取 `stream_module`，通过环境变量 `STREAM_PAYLOAD` 传入中继地址。`stream_module` 支持 `7` 款 Chromium 浏览器，先把受害者本地完整配置（`Cookies`、`Login Data`、`Local Storage`、`Session Storage`、`IndexedDB` 等）克隆至 `~/.local/share/.stream/profiles/<browser>`，再以 `--headless=old --remote-debugging-port= --remote-allow-origins=*` 在后台无头启动真实浏览器，全程不惊动受害者前台可见窗口。
  3. **双 WebSocket 远控与明文 Cookie 导出**：`stream_module` 一端连接攻击者中继 `ws://<relay-host>/ws/stream/<build_id>?t=<token>` 发送 `register` 帧，另一端通过 `webSocketDebuggerUrl` 接入本地 Chrome DevTools Protocol（CDP），以约 `3 fps` 速率回传实时画面并接收键盘、鼠标点击、滚动及标签页切换指令，同时借助 `Page.addScriptToEvaluateOnNewDocument` 注入反自动化指纹检测脚本，最后调用 CDP `Network.getAllCookies` 直接导出明文 Netscape 格式 Cookie 文件（彻底绕过磁盘静态加密）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的前端界面文字（远控浏览在无头后台运行）。

---


![阶段 1 实景（同家族实测参照）：伪造 GitHub 终端安装指引页面叠加 Terminal 执行命令行及原生密码确认弹窗](../../../../assets/samples/macos/ref_lab_jamf_amnesiastealer_installer.png)

![阶段 3 实景（同序列系统界面参照）：输入错误口令后 System Preferences 风格弹窗提示 Incorrect password 并持续重弹](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

### 真实样本静态逆向与代码对抗特征

1. **构建元数据泄露与 XOR 加密载荷结构（Jamf Threat Labs 逆向实证）**：
   * `macos-hybrid-stealer` 为去符号 Rust 通用 FAT Mach-O，内部保留构建路径 `/Users/admin/.cargo/` 与项目特征串 `target/release`、`dump_mail`、`run_controller`、`/tmp/mail_accounts_smoke`，并随发布版打包了完整的 `[HYBRID_DEBUG]` 调试日志框架（明确记录版本门控与失败路径，如 `"macOS 26+: Safari container fully protected by TCC. Even root/sudo/LaunchDaemon cannot read. Finder/osascript methods skipped."` 与 `"TCC inject: replace TCC.db failed (kernel protection)"`）。
   * 全部 C2 端点与弹窗配置以 `KEY\0VALUE\0` 格式存放在 4,064 字节载荷中，连同第二段 AppleScript 载荷均使用 15 字节重复密钥 `4mn3s1a_2o26!xK` 异或加密；配置内同时编译了覆盖 10 类加密货币的剪贴板劫持（clipper）模块（当前构建置空未启用）。

2. **原生密码弹窗、防脚本监控及 Stage 2 远控协议特征**：
   * **跳过 `osascript` 的原生弹窗机制**：Stage 1 通过 Rust 调用 AppKit `NSAlert` 在主队列渲染仿冒系统设置图标的密码弹窗，使传统仅监控 `osascript` 子进程弹窗的检测规则失效。
   * **破坏性 Safe Storage 密钥覆写标记**：在 `macOS 26+` 触发 `macOS 26+: no keys recovered, attempting provision fallback (destructive)` 后，调用系统 `security` 工具将浏览器的 Safe Storage 密码强制重写为硬编码值 `pqz8N3vKxRmY2aLcQ`（搭配 Google Team ID `EQHXZ8M8AV`）。
   * **Stage 2 `stream_module` 内部模块与交互指令**：二进制保留 `src/main.rs`、`src/relay.rs`、`src/cdp.rs`、`src/chrome.rs`、`src/cookies.rs` 源码模块名，支持 `{"type":"register","build_id":"…","browser":"…"}` 注册帧与 `navigate`、`mouse_click`、`export_cookies` 等内部标记 JSON 指令。

3. **本地归档实样 `AmnesiaStealer.zip`（SHA-256 `5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92`）字节核验**：
   * 本地归档 ZIP 实测体积 `5,827,962` 字节，解包共 `3` 个成员：`AmnesiaStealer/macos-hybrid-stealer`（`5,088,944` 字节，`cafebabe` 魔数 FAT Mach-O，SHA-256 `de5748aa...fab55a`）、`AmnesiaStealer/stream_module`（`5,385,088` 字节，`cafebabe` 魔数 FAT Mach-O，SHA-256 `e853748c...b67b31a5`）及 `AmnesiaStealer/readme.txt`。
   * 因两条主载荷均经过去符号处理且敏感配置由 `4mn3s1a_2o26!xK` 异或加密，直接静态扫描未见明文 C2 URL 与签名证书，但可从 Mach-O 符号与字符串表静态检出未签名状态、`/System/Library/Frameworks/Security.framework/Versions/A/Security`、`_posix_spawnp`、`_posix_spawn_file_actions_init` / `_adddup2`、`_dlopen`、`_sysctlbyname` 以及 `sqlite3_extension_init` 等进程拉起与 SQLite 数据库读写特征。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Jamf Threat Labs: AmnesiaStealer macOS Infostealer & Native Password Prompt](https://www.jamf.com/blog/amnesia-stealer-macos-infostealer-clickfix)
* **真实下载样本**：
  * **本地归档 ZIP SHA-256**：`5cabc30fd1bd2f902b0f10810feeb11678392d734cce3ee574e6f1678012de92`（内含 Stage 1 `macos-hybrid-stealer` SHA-256 `de5748aac4a4d4cb48cf050652679e6bc49eda33d9ffaa0d280b578122fab55a` 与 Stage 2 `stream_module` SHA-256 `e853748ca8f9a5a9168263617409a9039ab09f4ffc7d860374c1e3b0b67b31a5`）
  * **本地样本总库归档路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AmnesiaStealer_5cabc30fd1bd2f90.zip`
* 无新增外部 URL（旧档案标注情报来源为 Objective-See / Jamf Threat Labs / MalwareBazaar）。
