# [sample] 2024年11月虚构视频会议软件 MeetenAppSetup.dmg 仿系统密码框窃密样本分析（SHA-256: 2f516082）

* **攻击类型**：凭据钓鱼与密码框诱导（macOS 无公证恶意 DMG 安装包 + `osascript` 仿系统密码弹窗 + 钥匙串与加密钱包窃密）
* **活跃时间与地区**：首次捕获时间 `2024-11-21` · 定向瞄准高管与 Web3 从业者的虚假视频/投资面试场景（原始样本归档未披露具体受害区域分布、发案数或涉案金额）
* **涉事软件与样本**：
  * 伪装应用与原始交付文件名：`Meeten` / `MeetenAppSetup.dmg`（`6,519,616` 字节 / 6.52 MB，解包后 11.2 MB）
  * 恶意家族：`FakeMeeting-Meeten`
  * 签名与公证状态：无代码签名、未公证（`signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`）
  * 关联基础设施 / C2：MalwareBazaar 情报标签记录 `134[.]209[.]242[.]56`；本地解包字节中检出截断外链 `hxxps://e86fcc8fd9f8e41c81...`
  * 高危行为与目标路径：清除 `com.apple.quarantine` 隔离属性、`osascript` 仿系统密码框、读取 `/Library/Keychains/login[.]keychain`、Chrome/Opera/Brave/OperaGX 凭据与扩展、Ledger/Trezor 硬件钱包注入替换、Telegram Desktop `tdata`
  * 主载荷 SHA-256：`2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb`
  * 归档包 SHA-256：`a8f210aea3d16f9dc726fee4eed4381c67a09449b4fec47c4c7aaf56e9dc3802`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeMeeting-Meeten_2f516082a8b5_2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeMeeting-Meeten_2f516082a8b5cdc3.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（虚假投资/招聘面试诱导）

* **行为序列与强迫交互**：
  1. 攻击者复制 `Crazy Evil` / `GrassCall` 社工剧本，针对高管与 Web3 从业者发起虚假投资洽谈或招聘面试邀约，使用虚构专业视频会议品牌 `Meeten` 以避开主流会议软件的已知签名与信誉校验。
  2. 在面试即将开始的紧迫时间节点，施害方声称接入会议需要安装专用客户端，向目标投递 `6.52 MB` 无公证磁盘映像 `MeetenAppSetup.dmg`。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 施害方在虚假投资或招聘面试开始前，以“需要安装专用会议客户端连接会话”为由向受害者施压，催促其下载并运行 `MeetenAppSetup.dmg`。

#### 阶段 2：诱导挂载与绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者双击挂载 `MeetenAppSetup.dmg` 后，系统展示带有定制深绿色背景图（`has_bg_image=true`）的 Finder 引导窗口，营造正规会议软件安装体验。
  2. 由于内部 Mach-O 可执行文件未签名且未经过 Apple 公证（`signed=false`、`certs=[]`），直接双击会被 macOS Gatekeeper 拦截；引导界面以清晰箭头标注两步操作指引，诱导用户执行“右键点击 -> 点击打开”，手动绕过系统安全拦截。
  3. 程序启动后利用 `unzip -o -d/Applications` 释放或落盘至 `/Applications` 目录，并调用 `xattr com[.]apple[.]quarantine` 清除下载隔离属性标记。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 引导界面文案】**
> * `"meeten"`
> * `"To connect the session"`（要连接会话）
> * `"1 STEP RIGHT CLICK"`（第 1 步：右键点击）
> * `"2 STEP CLICK OPEN"`（第 2 步：点击打开）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 2f516082a8b5）：绿色标题栏窗口标有 meeten，内为深绿色对话框，引导用户按两步执行右键打开以绕过 Gatekeeper（画面实景：顶部写 To connect the session，列出 1 STEP RIGHT CLICK 与 2 STEP CLICK OPEN 两步箭头指引）](../../../../assets/samples/macos/2f516082a8b5_bundle_ui.png)

#### 阶段 3：端内强迫交互与仿系统密码框索密

* **行为序列与强迫交互**：
  1. 恶意程序启动后并不提供真实视频会议界面，而是通过 `_posix_spawnp` 子进程拉起 `osascript`（或仿原生认证模态框），弹出高仿 macOS `SecurityAgent` 风格的密码授权弹窗，以安装尚未完成、需要系统授权继续为由索取本机登录密码。
  2. 初次弹窗刻意保留 `Cancel`（取消）与 `OK`（好）双按钮以模拟官方授权框降低戒心，但点击取消会被循环拦截并重弹窗口。
  3. 若用户留空或输入错误口令，弹窗在本地校验失败后切换为递进报错重输提示框，配合“在安装完成前请勿关闭窗口”的施压提示迫使受害者交出真实开机口令。
* **真实诱骗原话 / 界面文案**：

> **【样本解包二进制内嵌 `osascript` 提示原话】**
> * `"Get password: Please don't close the window until the installation is complete"`（获取密码：在安装完成前请勿关闭此窗口）
>
> **【同序列参照弹窗界面文案（非本包静态明文直出）】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（`com.apple.audio.driver2` 想要进行更改。输入您的密码以允许此操作。）
> * `"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景初态（同序列真实权限/密码界面参照）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗，模拟 SecurityAgent 认证框以降低戒心（画面实景：锁图标旁写 com.apple.audio.driver2 wants to make changes. Enter your password to allow this.，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景递进态（同序列真实权限/密码界面参照）：经本地校验失败后切换为递进报错重输提示框，迫使受害者交出真实开机口令（画面实景：macOS System Preferences 风格窗口，橙色挂锁图标旁提示 Incorrect password. Please try again. (4/10)，下方为蓝色边框密码输入框与 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：多源凭据窃密、硬件钱包替换与打包外传

* **行为序列与强迫交互**：
  1. 截获用户登录口令后，窃密器通过 `Security` 框架、`IOKit`、`SystemConfiguration` 与 `_sysctlbyname` 采集宿主设备指纹，并利用 `pkill` 终止目标浏览器进程以释放数据库文件锁。
  2. 通过内置 `libsqlite3` 与 `saltysalt` 解密模块读取 Chrome、Opera、Brave 与 OperaGX 的 `Login Data`、`Local Extension Settings` 等本地存储，同时提取 `/Library/Keychains/login[.]keychain`（导出为 `Keychain[.]txt`）、`/Documents/data/Wallets/`、`Cards[.]txt` 与 Telegram Desktop `tdata` 会话数据。
  3. 探测主机上的 Ledger 与 Trezor 硬件钱包应用，尝试执行注入或下载替换（`Found Ledger, try to inject` / `Download new ledger`）。
  4. 将窃取的口令、钱包、银行卡与自动填充数据集中压缩打包并向远端基础设施外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与签名特征**：
  * 外层 DMG 体积 `6,519,616` 字节，解包后 11.2 MB；`has_bg_image=true`，`plists=[]`，`scripts=[]`。
  * 内层载荷为基于 Rust 构建的 `x86_64` / `arm64` 双架构 Mach-O（`sym_count=244`、`ncmds=28`），`code_sig` 实测 `signed=false`、`adhoc=false`、`certs=[]`、`entitlements=[]`，无签名且无公证。
* **关键导入符号与链接框架**：
  * 链接框架：`AppKit`、`Security`、`SystemConfiguration`、`IOKit`、`libsqlite3`。
  * 子进程编排与指纹采集符号：`_posix_spawnp`、`_posix_spawn_file_actions_adddup2`、`_posix_spawnattr_setpgroup`、`_sysctlbyname`。
  * 数据库直接读取符号：`_sqlite3_open_v2`、`_sqlite3_prepare_v2`、`_sqlite3_column_text`。
* **解包明文业务字符串与对抗特征**：
  * 假密码框与交互锚点：`Opened ask-password window`、`Opened build`、`Get password: Please don't close the window until the installation is complete`。
  * 隔离绕过与文件落地命令：`pkill`、`unzip -o -d/Applications`、`xattr com[.]apple[.]quarantine`。
  * 浏览器、钥匙串与钱包目标路径：`Login Data`、`Local Extension Settings`、`saltysalt`、`/Library/Keychains/login[.]keychain`、`Keychain[.]txt`、`/Documents/data/Wallets/`、`Cards[.]txt`、`tdata`。
  * 钱包劫持与打包外传串：`Found Ledger, try to inject`、`Download new ledger`、`Start zipping passwordswalletscreditsautofillshardwares`、`Start sending`、截断外链 `hxxps://e86fcc8fd9f8e41c81...`。
* **静态分析边界说明**：`134[.]209[.]242[.]56` 与 `Meeten` 品牌名称及 `MeetenAppSetup.dmg` 文件名源自 MalwareBazaar 外部情报元数据与同族案例，本地解包字节中未出现 `Meeten` 明文品牌串，外联地址在本地字节中仅见截断的 `hxxps://e86fcc8fd9f8e41c81...`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报告链接（本篇为基于本地持久化实样与逆向元数据重构的样本档案，样本元数据源自 MalwareBazaar）。
* **真实下载样本**：
  * 样本家族 / 平台：`FakeMeeting-Meeten` / `macOS DMG`
  * 主载荷 SHA-256：`2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb`
  * 原始归档 SHA-256：`a8f210aea3d16f9dc726fee4eed4381c67a09449b4fec47c4c7aaf56e9dc3802`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeMeeting-Meeten_2f516082a8b5_2f516082a8b5cdc30ccb09b15018aa006f3ce59055006cb22230496f625b61cb.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeMeeting-Meeten_2f516082a8b5cdc3.dmg`
