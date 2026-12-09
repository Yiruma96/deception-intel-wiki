# [sample] AMOS_TradingViewSysPrefDialog_ce3c57e6（冒充 `Trading View` 触发假 System Preferences 密码框的窃密器实样剖析）

* **攻击类型**：密码框诱导 · 冒充桌面行情终端 + `NSTask` 派生 `osascript` 假 System Preferences 密码框与 `dscl` 活体验密窃密
* **活跃时间与地区**：Objective-See 公开恶意样本归档（2026-12-06 纳入本地实测分析） · 面向 macOS 加密资产与金融交易用户 · 关联定量指标为归档包 `10,231,087` 字节（含 5 项），内层核心 Mach-O 二进制 `790,688` 字节
* **涉事软件与样本**：
  * **伪装应用与家族**：冒充 `Trading View`（归档内路径 `AtomicStealer/Trading View`） · 所属家族 `AtomicStealer (AMOS)`
  * **样本格式与签名状态**：`Mach-O Universal Fat`（magic `cafebabe00000002`，含 `x86_64` AppKit + Swift 切片） · 原归档记录 Ad-Hoc 临时签名 `id=huy-55554944ea13e6c02eaf3a6ca71dc5742a9f368b`（本地字节核验 `bin_certs` 为空，无 Apple Developer ID 证书链）
  * **样本哈希**：
    * 核心二进制 `Trading View` SHA-256：`ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a`
    * `AtomicStealer.zip` 归档 SHA-256：`957a4433d057ddfac7861e2fdedde7bcffdc8e2d887720528ce6bf8a1c0a644d`
  * **关联归档与本地路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_ce3c57e6c025_AtomicStealer.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_ce3c57e6c025911a.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（冒充 `Trading View` 诱导右键绕过 Gatekeeper）

* **行为序列与强迫交互**：
  1. 攻击者通过假下载页面、DMG 镜像或恶意广告诱导 macOS 用户下载名为 `Trading View` 的桌面行情客户端压缩包/镜像。
  2. 为规避 macOS Gatekeeper 对未公证应用拦截，投毒 DMG 窗口内嵌可视化分步指引，引导用户右键点击 `Trading View` 图标并选择 `Open` 强行放行执行。
* **真实诱骗原话 / 界面文案**：

> **【同品牌投毒 DMG 引导文案（来自实景参考图）】**
> * `"1 Right Click on the icon below"`（直译：「1 右键点击下方图标」）
> * `"2 Click open"`（直译：「2 点击打开」）

![阶段 1 实景（同品牌参考）：AtomicStealer 冒充 Trading View 引导右键点击 Open 绕过 Gatekeeper 的 DMG 界面（画面实景：macOS 桌面窗口标题为 Trading View，背景叠加“1 Right Click on the icon below”与“2 Click open”指引，Trading View 图标已展开右键菜单并高亮 Open）](../../../../assets/samples/macos/ref_lab_objsee_tradingview_dmg_lure.png)

#### 阶段 2：原生外壳掩护与进程派生

* **行为序列与强迫交互**：
  1. 用户运行 `790,688` 字节的 `Trading View` Universal Fat Mach-O（基于 AppKit + Swift 构建应用外壳降低戒心）后，主程序先调用 `systeminfo()` 采集主机指纹信息。
  2. 随后程序并不直接使用自身 GUI 窗口，而是通过 Objective-C 类 `NSTask` 派生 `osascript` 子进程动态构造系统级认证对话框，借系统原生进程渲染脱离自身应用身份疑点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互与假 System Preferences 密码框 + 活体验密

* **行为序列与强迫交互**：
  1. `osascript` 执行 `display dialog` 弹出带有 `hidden answer` 密码掩码框的模态弹窗，标题与图标伪装为 macOS 原生 `System Preferences`，正文谎称 macOS 需要访问系统设置以完成配置，索取用户管理员密码。
  2. 一旦用户输入密码，程序立即在本地调用 `dscl /Local/Default -authonly` 对口令进行活体验密；若用户留空、点击取消或输入错误口令，弹窗循环重弹并切换报错提示，迫使用户交出真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【样本静态提取假系统密码弹窗文案】**
> * 字节实测确认前缀原串：`"macOS needs to access System settings %s"`（直译：「macOS 需要访问系统设置 %s」）
> * 原归档完整提取 AppleScript 参数：`display dialog "macOS needs to access System settings..." with title "System Preferences" with icon file "System:Library:CoreServices:..."`（注：本地磁盘字节级复核明确提取到 `osascript` 调用及 `"macOS needs to access System settings %s"` 字符串前缀，完整标题与图标串系原归档记录）

![阶段 3 实景（同序列参考 · 初态）：保留 Cancel 与 OK 伪双按钮的高仿 macOS 系统授权弹窗（画面实景：锁图标旁显示“com.apple.audio.driver2 wants to make changes.”与“Enter your password to allow this.”，用户名已填 user，密码框为空，底部有 Cancel 与 OK 按钮）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 递进报错态）：本地验密失败后的 System Preferences 风格重输提示框（画面实景：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮）](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：钥匙串、浏览器与多款加密钱包全量收割

* **行为序列与强迫交互**：
  1. 验证密码有效后，内置 `keychain()` 函数结合命令行直接读取 `/Library/Keychains/login[.]keychain-db` 并执行 `security ... find-generic-password -ga 'Chrome'` 提取浏览器明文存储凭据。
  2. 程序调用 C++ 文件系统迭代器 `recursive_directory_iterator` 递归遍历 Firefox `Profiles` 目录、Chrome/Safari 数据目录及多款加密货币钱包存储路径（涵盖 `MetaMask`、`CardWallet`、`TronWallet`、`Binance Chain Wallet`、`Math Wallet`、`Coinbase Wallet`、`Ronin Wallet`），随后压缩打包外传至 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制形态与 Mach-O 符号表实证**：核心载荷 `ce3c57e6_Trading View` 精确大小 `790,688` 字节，magic `cafebabe00000002`（Universal Fat Mach-O，AppKit + Swift）。静态符号表直接导出核心攻击函数：
  * `_OBJC_CLASS_$_NSTask`：派生 `osascript` 与 shell 子进程的执行入口
  * `__Z8keychainv`：钥匙串凭据读取函数
  * `__Z10systeminfov`：主机指纹采集函数
  * `__ZNSt3__14__fs10filesystem28recursive_directory_iterator...`：递归枚举浏览器配置与钱包目录的 C++ 标准库迭代器
* **高价值明文字符串锚点**：
  * 假弹窗与活体验密：`osascript`、`"macOS needs to access System settings %s"`、`dscl /Local/Default -authonly`
  * 钥匙串与浏览器路径：`/Library/Keychains/login[.]keychain-db`、`security ... find-generic-password -ga 'Chrome'`、Firefox `Profiles`
  * 目标加密钱包清单：`MetaMask`、`CardWallet`、`TronWallet`、`Binance Chain Wallet`、`Math Wallet`、`Coinbase Wallet`、`Ronin Wallet`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：暂无新增独立外部网页报告（本篇为 Objective-See 公开在野样本实测逆向剖析，关联母事件：`wiki/[密码框诱导] Credential Phishing/[事件] Atomic macOS Stealer AMOS 2025演进新增持久化后门与ClickFix分发.md`）。
* **真实下载样本**：
  * 来源池：`Objective-See Archive`（`AtomicStealer.zip`）
  * 完整 SHA-256：`ce3c57e6c025911a916a61a716ff32f2699f3e3a84eb0ebbe892a5d4b8fb9c7a`（归档 SHA-256：`957a4433d057ddfac7861e2fdedde7bcffdc8e2d887720528ce6bf8a1c0a644d`）
  * 本地归档路径：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/AtomicStealer_ce3c57e6c025_AtomicStealer.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/AtomicStealer_ce3c57e6c025911a.bin`
