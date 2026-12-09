# [sample] macOS_RustyPages_SolanaDDR_ARM64_5cee6368（ARM64 Rust 加载器 RustyPages 借助 Solana 主网 RPC 死信箱寻址与后置密码窃取样本）

* **攻击类型**：macOS 密码框诱导与去中心化 C2 加载器（Credential Phishing / On-Chain DDR Loader）· ARM64 Rust 加载器清除隔离属性、经区块链 RPC 死信箱解析 C2 并拉起下游假密码框窃密
* **活跃时间与地区**：归档自 Objective-See 本地恶意样本库（`2026-12-07` 核验） · 针对 Apple Silicon（ARM64）macOS 桌面端及区块链/Solana 生态用户（原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：载荷文件名 `updeventsd`（归档内路径 `RustyPages/updeventsd`，体积 `277,296` 字节，Mach-O ARM64 Rust 编译产物）；Ad-Hoc 临时签名（无有效证书与 Entitlements；静态 `signing_id=loader-c59dd7580c0d3e4c`，情报档案另记 `loader-2c63a3231a81c5cf`）；恶意家族 `RustyPages`（AMOS 系加载器；关联主事件：`[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场`）；伪装与落地路径 `com[.]apple[.]dockstorage`、`Library/LaunchAgents/[.]plist`、`/tmp/udropper_ban`；链上死信箱接口 `hxxps://api[.]mainnet-beta[.]solana[.]com`（Solana 主网 RPC `getTokenSupply`）、硬编码回退 C2 `hxxp://103[.]245[.]231[.]111:44974/`；样本 SHA-256 `5cee6368c6a9922a81a03831979947db8e5365986b4ad725c552ab6018a083b3`（归档包 SHA-256 `ca1b789cb09068f75770d82dbb8e7b8ba60a4e41df7aa4648d0b78fb2c374725`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/RustyPages_5cee6368c6a9_RustyPages.zip` 与 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/RustyPages_5cee6368c6a9922a.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：区块链工具诱饵投递与 Gatekeeper 剥离

* **行为序列与强迫交互**：
  1. 依据同族分发模式，攻击者以伪造的区块链/Solana 相关工具诱导受害者下载 `updeventsd` 并右键“仍要打开”绕过 Gatekeeper 对临时签名二进制的默认拦截。
  2. 载荷进入执行后，利用 `xattr -c && chmod 777` 剥离 `com.apple.quarantine` 隔离属性并赋予可执行权限，结合苹果风格标识 `com[.]apple[.]dockstorage` 进行伪装，并在 `/tmp/udropper_ban` 与 `Library/LaunchAgents/[.]plist` 部署持久化及清理动作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：Solana 主网 RPC 死信箱动态解析 C2

* **行为序列与强迫交互**：
  1. 加载器通过 `posix_spawn` 家族系统调用拉起子进程执行 shell 指令，规避部分静态监控。
  2. 向合法区块链公共节点 `hxxps://api[.]mainnet-beta[.]solana[.]com` 发起 `getTokenSupply` RPC 查询，将链上返回数据作为死信箱（Dead Drop Resolver）解析真实 C2 地址；若链上寻址受阻，则回退连接硬编码 IP `hxxp://103[.]245[.]231[.]111:44974/` 并解析 JSON 指令载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：拉起下游伪双按钮假密码框与递进重弹诱导

* **行为序列与强迫交互**：
  1. 按 RustyPages / AMOS 下游载荷的典型交互序列，加载器拉起的窃密载荷首先弹出保留 `Cancel` 与 `OK` 双按钮的高仿 macOS 系统授权认证框，以降低受害者戒心；若点击取消则被循环重弹拦截。
  2. 当受害者留空或输入虚假口令时，界面切换为 `Incorrect password` 递进报错态迫使其交出真实开机密码。
* **真实诱骗原话 / 界面文案**：

> **【同序列参照界面文案 · 伪双按钮系统授权初态】**
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（“com.apple.audio.driver2 想要进行更改。输入您的密码以允许此操作。”）
>
> **【同序列参照界面文案 · 输错递进报错重弹态】**
> * `"Incorrect password. Please try again. (4/10)"`（“密码不正确。请再试一次。(4/10)”）

![阶段 3 实景（同序列参照 · 初态）：保留 Cancel / OK 伪双按钮的高仿 macOS 系统授权弹窗](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参照 · 递进报错态）：口令校验失败后切换为 Incorrect password 递进重弹提示框](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：剪贴板读取与多指令凭据采集外传

* **行为序列与强迫交互**：
  1. 载荷链接 `AppKit` / `CoreGraphics` 与 `CloudKit` / `CoreData`，利用 `_NSPasteboardTypeString` 与 `NSPasteboard#pasteboardItems` 读写剪贴板数据（可用于监控或读取钱包地址/敏感文本）。
  2. 依据内置 `password`、`keyboard`、`commands`、`location` 指令字表采集凭据、键盘与位置信息，并结合下游窃密链收集钥匙串与浏览器数据回传 C2。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **二进制格式与签名特征**：实测体积 `277,296` 字节，原生 ARM64 Rust Mach-O 可执行文件；`adhoc=true`（无开发者证书、无 Entitlements），CodeDirectory `signing_id=loader-c59dd7580c0d3e4c`（档案另记 `loader-2c63a3231a81c5cf`）。
* **系统调用与链接框架**：导入 12 个 `posix_spawn` 家族符号（包括 `_posix_spawnp`、`_posix_spawnattr_setpgroup`、`_posix_spawnattr_setsigdefault`、`_posix_spawn_file_actions_init`、`_posix_spawn_file_actions_adddup2`、`_posix_spawn_file_actions_destroy`），以及剪贴板符号 `_NSPasteboardTypeString`；链接框架含 `AppKit`、`Foundation`、`CoreGraphics`、`CloudKit`、`CoreData`。
* **实测字符串与证据边界**：二进制明文实测包含 `hxxps://api[.]mainnet-beta[.]solana[.]com`（`getTokenSupply`）、`hxxp://103[.]245[.]231[.]111:44974/`、`Can't find json part!`、`password/keyboard/commands/location`、`NSPasteboard#pasteboardItems`、`xattr -c  && chmod 777 sh -c com[.]apple[.]dockstorage`、`launchctl remove /tmp/udropper_ban` 与 `Library/LaunchAgents/[.]plist`；假密码框逐字提示文案由下游 AMOS 载荷呈现，Rust 加载器本体明文中不包含弹窗 UI 文本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 ObjectiveSee_Local 单包实样逆向与档案归档整理）
* **真实下载样本**：
  * 来源池：`ObjectiveSee_Local` · 样本 SHA-256：`5cee6368c6a9922a81a03831979947db8e5365986b4ad725c552ab6018a083b3`（归档 SHA-256：`ca1b789cb09068f75770d82dbb8e7b8ba60a4e41df7aa4648d0b78fb2c374725`）
  * 本地样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/RustyPages_5cee6368c6a9_RustyPages.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/RustyPages_5cee6368c6a9922a.bin`
