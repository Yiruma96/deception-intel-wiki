# [sample] 2025年5月仿冒 Microsoft Teams 企业客户端 DMG 窃密样本分析（SHA-256: 7ccf7d51）

* **攻击类型**：凭据钓鱼与密码框诱导（macOS 仿冒企业办公软件无公证 DMG + `osascript` 强制重试假密码框 + 多源凭据与钱包窃密）
* **活跃时间与地区**：首次捕获时间 `2025-05-12` · 针对企业 Mac 办公网外部客户会议或搜索广告导流场景（原始样本归档未披露具体地区分布、发案数或涉案金额）
* **涉事软件与样本**：
  * 伪装应用与原始交付文件名：`Microsoft Teams` / `MicrosoftTeams.dmg`（`4,742,128` 字节 / 4.74 MB，解包后 `9,312,256` 字节；正版 Microsoft Teams macOS 安装包为 `Microsoft Corporation` 签名的 `.pkg`，体积逾 200 MB）
  * 恶意家族：`FakeTeams-DMG`（内部 Mach-O 构建标识 `BUILD_NAME Dev7[.]8[.]7`）
  * 签名与公证状态：无代码签名、未公证（`signed=false`、`signing_id=""`、`certs=[]`、`entitlements=[]`）
  * 关联基础设施 / C2：解包字节中检出截断外链 `hxxps://e86fcc8fd...`
  * 高危行为与目标路径：`osascript` 强制重试假密码框、读取 `/Library/Keychains/login[.]keychain`、Chrome/Firefox/Opera/Brave 数据库与 `saltysalt` 解密、`/Documents/data/Wallets/`、`Cards[.]txt`、Telegram Desktop `tdata`、`IOPlatformUUID` 指纹采集
  * 主载荷 SHA-256：`7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f`
  * 归档包 SHA-256：`b13591fab9581a9bd0bfcb9d935f4a28f96ef77e170559c4b14d943019388864`
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeTeams-DMG_7ccf7d51c42b_7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeTeams-DMG_7ccf7d51c42b62fe.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（企业外部会议与搜索广告投毒）

* **行为序列与强迫交互**：
  1. 攻击者通过钓鱼邮件、外部客户会议邀约或搜索引擎广告下载页，向企业 Mac 办公网员工投递伪装为 `Microsoft Teams` 客户端的 `MicrosoftTeams.dmg`。
  2. 该恶意 DMG 体积仅为 `4.74 MB`，不足正版官方 `.pkg` 安装包（逾 200 MB）的 3%，且采用纯拖拽镜像格式（`scripts=[]`），以此避开部分针对 `.pkg` 安装脚本的检测面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 施害方在企业外部客户会议或搜索广告下载页场景下，诱导 Mac 员工下载并安装伪装为正版 `Microsoft Teams` 客户端的 `MicrosoftTeams.dmg`。

#### 阶段 2：诱导挂载与绕过 Gatekeeper

* **行为序列与强迫交互**：
  1. 受害者挂载 `MicrosoftTeams.dmg` 后，Finder 呈现带有定制白色安装辅助背景图（`has_bg_image=true`）的窗口，左上角放置仿冒蓝紫色 Teams 图标。
  2. 因内层可执行体无任何代码签名与公证（`signed=false`、`certs=[]`），背景图通过虚线圆点引导用户执行“第 1 步右键点击 -> 第 2 步点击打开”，手动绕过 Gatekeeper 拦截并启动恶意载荷。
* **真实诱骗原话 / 界面文案**：

> **【本样本实提 DMG 引导界面文案】**
> * `"1 STEP RIGHT CLICK"`（第 1 步：右键点击）
> * `"2 STEP CLICK OPEN"`（第 2 步：点击打开）

![阶段 2 实景（本样本实提载荷前置诱导界面，SHA-256 前缀 7ccf7d51c42b）：白色安装辅助界面，左上角为仿冒 Teams 蓝色图标，引导用户按两步执行右键打开以绕过 Gatekeeper（画面实景：列出 1 STEP RIGHT CLICK 与 2 STEP CLICK OPEN 文字及虚线圆点指引）](../../../../assets/samples/macos/7ccf7d51c42b_bundle_ui.png)

#### 阶段 3：端内强迫交互与强制重试假密码框

* **行为序列与强迫交互**：
  1. 载荷运行后通过 `_posix_spawnp` 子进程拉起 `osascript`（或原生 AppKit 对话框），弹出仿 macOS 系统认证模态框，索取本机登录密码。
  2. 初始弹窗保留 `Cancel`（取消）与 `OK`（好）双按钮模拟真实 `SecurityAgent` 认证框以降低戒心，点击取消会被拦截重弹。
  3. 当用户留空或输入错误口令时，样本内置的强制重试逻辑触发（对应二进制明文 `Incorrect password. Start force mode`），循环弹出错误重输提示框持续施压，直至获取有效开机密码。
* **真实诱骗原话 / 界面文案**：

> **【样本解包二进制内嵌交互状态原话】**
> * `"Get password: Incorrect password. Start force mode"`（获取密码：密码不正确。启动强制模式）
>
> **【同序列参照弹窗界面文案（非本包静态明文直出）】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（`com.apple.audio.driver2` 想要进行更改。输入您的密码以允许此操作。）
> * `"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景初态（同序列真实权限/密码界面参照）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗，模拟 SecurityAgent 认证框以降低戒心（画面实景：锁图标旁写 com.apple.audio.driver2 wants to make changes. Enter your password to allow this.，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景递进态（同序列真实权限/密码界面参照）：经本地验密失败后切换为递进报错重输提示框，迫使受害者交出真实开机口令（画面实景：macOS System Preferences 风格窗口，橙色挂锁图标旁提示 Incorrect password. Please try again. (4/10)，下方为蓝色边框密码输入框与 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：多源凭据采集、硬件指纹收集与打包外传

* **行为序列与强迫交互**：
  1. 通过 `ioreg-c IOPlatformExpertDevice`、`IOKit` 与 `_sysctlbyname` 采集主机硬件 UUID 指纹。
  2. 调用 `libsqlite3`（`_sqlite3_open_v2` / `_prepare_v2` / `_column_text` / `_column_blob` / `_step`）与 `Security` 框架，执行 `SELECT origin_url, username` 并通过 `saltysalt` 模块（`src/browsers/chrome/modules/decryptors[.]rs`）解密 Chrome 等浏览器的登录凭据与 Cookies。
  3. 同步搜刮 `Library/Keychains/login[.]keychain`（导出 `Keychain[.]txt`）、`/Documents/data/Wallets/`、`Cards[.]txt` 与 Telegram Desktop `tdata`（模块 `src/pussy/modules/tg[.]rs`）。
  4. 执行 `Start zipping` 将 `passwordswalletscreditsautofillshardwares` 打包压缩并触发 `Start sending` 向外发送。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向受害者的交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制与签名特征**：
  * 外层 DMG 体积 `4,742,128` 字节，解包后 `9,312,256` 字节；`dmg.status=ok`、`has_bg_image=true`、`plists=[]`、`scripts=[]`。
  * 内层载荷为 Rust 编写的 `x86_64` / `arm64` 双架构 Mach-O（`x86_64 sym_count=244`、`arm64 sym_count=267`），`code_sig` 实测 `signed=false`、`signing_id=""`、`certs=[]`、`entitlements=[]`。
* **关键导入符号与链接框架**：
  * 链接框架：`AppKit`、`Foundation`、`Security`、`IOKit`、`SystemConfiguration`、`libsqlite3`。
  * 进程编排与指纹采集符号：`_posix_spawnp`、`_posix_spawn_file_actions_adddup2`、`_posix_spawnattr_setflags`、`_dlopen`、`_sysctlbyname`。
  * SQLite 读取符号：`_sqlite3_open_v2`、`_sqlite3_prepare_v2`、`_sqlite3_column_text`、`_sqlite3_column_blob`、`_sqlite3_step`。
* **解包明文字符串与模块路径**：
  * 构建与假密码框状态串：`BUILD_NAME Dev7[.]8[.]7`、`Opened ask-password window`、`Get password: Incorrect password[.] Start force mode`。
  * 源码模块与采集路径：`src/browsers/chrome/modules/decryptors[.]rs`、`src/pussy/modules/tg[.]rs`、`SELECT origin_url, username`、`saltysalt`、`Library/Keychains/login[.]keychain`、`Keychain[.]txt`、`/Documents/data/Wallets/`、`Cards[.]txt`、`tdata`、`ioreg-c IOPlatformExpertDevice`。
  * 打包外传串：`Start zipping`、`passwordswalletscreditsautofillshardwares`、`Start sending`、截断外链 `hxxps://e86fcc8fd...`。
* **静态分析边界说明**：`MicrosoftTeams.dmg` 文件名、仿冒 Microsoft Teams 品牌及与正版 200 MB `.pkg` 的对照均来自 MalwareBazaar 外部情报记录，本地解包字节明文中未见 Teams 品牌字样，完整 C2 地址在本地字节中仅见截断前缀 `hxxps://e86fcc8fd...`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无外部独立网页报告链接（本篇为基于本地持久化实样与逆向元数据重构的样本档案，样本元数据源自 MalwareBazaar）。
* **真实下载样本**：
  * 样本家族 / 平台：`FakeTeams-DMG` / `macOS DMG`
  * 主载荷 SHA-256：`7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f`
  * 原始归档 SHA-256：`b13591fab9581a9bd0bfcb9d935f4a28f96ef77e170559c4b14d943019388864`
  * 本地样本总库路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/FakeTeams-DMG_7ccf7d51c42b_7ccf7d51c42b62fe11914ba8707597f4eeeb26d1172abf72efa4a69e2579323f.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/FakeTeams-DMG_7ccf7d51c42b62fe.dmg`
