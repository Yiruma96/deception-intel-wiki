# [sample] Banshee Rust 重构 ARM64 架构 macOS 浏览器凭据与加密钱包窃密器（dea72cdd）

* **攻击类型**：密码框诱导 · macOS 原生二进制窃密与假系统密码框诱骗（Banshee 家族 Rust ARM64 重构变体）
* **活跃时间与地区**：2025-12-15（MalwareBazaar 首次捕获） · 地区未披露 · 单个捕获样本 `crypto-win`（ARM64 单架构 Mach-O 二进制，体积 `576,192` 字节），面向 8 款主流浏览器凭据库及 7 款加密钱包。
* **涉事软件与样本**：恶意家族 `Banshee`（Rust crate 名 `mac_os_stealer`）；伪装投递文件名 `crypto-win`（以加密钱包/交易工具名义诱饵分发）；Ad-Hoc 临时签名（`flags=0x20002`，`adhoc=true`，签名标识 `mac_os_stealer-0063b5638896729d`，无 Apple 开发者证书 `certs=[]`、`entitlements=[]`）；目标浏览器 `Chrome`、`Firefox`、`Brave`、`Microsoft Edge`、`Vivaldi`、`Yandex`、`Opera`、`OperaGX`；目标钱包 `Electrum`、`Guarda`、`Wasabi`、`Atomic`、`Ledger Live`、`Exodus`、`Coinomi`；本地测试端口痕迹 `127[.]0[.]0[.]1:3030`，Rust 依赖文档链接 `hxxps://docs[.]rs/getrandom#nodejs-es-module-support`（非 C2，静态明文未见 C2 或钓鱼域名）；SHA-256 `dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d`；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Banshee_dea72cdd7c9d_dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_dea72cdd7c9dfc49.macho`（原归档路径 `corpus/samples/unpacked/dea72cdd7c9dfc49/dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.macho`、`corpus/samples/raw/dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：加密工具伪装投递与反分析探测

* **行为序列与强迫交互**：
  1. 样本以 `crypto-win` 命名包装为加密钱包或交易行情相关工具投递给 macOS 用户，内部为 `576,192` 字节的 ARM64 单架构 Rust 原生 Mach-O 二进制，仅携带 Ad-Hoc 临时签名（`mac_os_stealer-0063b5638896729d`），未取得任何 Apple 开发者签名或公证。
  2. 运行初期首先触发内置环境检测逻辑（包含 `VM Check` 与 `Debugger Check Result:` 探测），并调用 `mac_os_stealer::system_info::get_system_info` 与 `_sysctl` 收集宿主系统基本信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：前置模态假系统密码框诱导（同家族序列参照）

* **行为序列与强迫交互**：
  1. 样本静态导入完整 `posix_spawn` 家族系统调用（`_posix_spawnp`、`_posix_spawn_file_actions_adddup2`、`_posix_spawnattr_setpgroup`），具备拉起子进程执行 `osascript` 与 `dscl` 验密命令的能力。
  2. 在 `Banshee` 家族同类行为序列中，程序会在展示任何真实应用主界面之前先行弹出标题冒充 `System Preferences` 的模态密码框，借安装初始化或安全组件校验名义套取用户开机口令（注：本单包二进制静态字符串未提取到逐字弹窗文案，下图为同家族同行为序列的真实界面参照）。
* **真实诱骗原话 / 界面文案**：

> **【同家族前置假系统密码框界面文案（参照截图实景）】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置”想要进行更改。输入您的密码以允许此操作。）

![阶段 2 实景（同家族行为序列参照）：Banshee 家族在展示真实应用主界面前先行弹出冒充 System Preferences 的模态密码框，灰色系统弹窗配橙色挂锁图标、提示 System Preferences wants to make changes. Type your password to allow this. 及密码框与 OK 按钮](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：进程强杀解锁与浏览器凭据库/加密钱包收割

* **行为序列与强迫交互**：
  1. 为规避目标浏览器运行期间的 SQLite 数据库文件锁，样本显式调用 `killall` 强行终止相关浏览器进程。
  2. 随后由 `src/browsers.rs` 依次扫描 `Chrome`、`Firefox`、`Brave`、`Microsoft Edge`、`Vivaldi`、`Yandex`、`Opera`、`OperaGX` 的 `Login Data`、`logins.json`、`Local State`、`Cookies`、`History`、`Autofills` 与 `Local Extension Settings` 目录。
  3. 同时调用 `Wallets::collect_wallet_data` 定向遍历 `Electrum`、`Guarda`、`Wasabi`、`Atomic`、`Ledger Live`、`Exodus` 与 `Coinomi` 7 款加密钱包数据目录，记录加密前后文件大小统计并准备打包外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：假损坏报错尾窗退场掩护（同家族序列参照）

* **行为序列与强迫交互**：
  1. 在 `Banshee` 家族标准退场序列中，后台凭据与钱包文件收集完毕后，程序向受害者弹出伪造的「应用已损坏且无法打开，建议推出磁盘映像」报错警告窗。
  2. 受害者点击 `Eject Disk Image` 自行卸载磁盘映像，从而掩盖后台已完成静默窃密的事实（注：下图为同序列假损坏报错尾窗的真实界面参照）。
* **真实诱骗原话 / 界面文案**：

> **【同家族假损坏报错退场弹窗文案（参照截图实景）】**
> * `"“TinkaOTP” is damaged and can’t be opened. You should eject the disk image."`（“TinkaOTP”已损坏且无法打开。您应该推出该磁盘映像。）

![阶段 4 实景（同家族行为序列参照）：窃密完成后弹出伪造损坏警告弹窗，黄色三角叹号图标提示应用已损坏并建议推出磁盘映像，含 Eject Disk Image 与 Cancel 按钮以掩护退场](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Rust 原生工程与符号保留**：二进制保留完整 Rust 模块与开发者构建路径痕迹，包括 `/Users/jacob/.rustup/...`、`src/browsers.rs`、`src/tools.rs`、`src/main.rs`、系统信息符号 `__ZN14mac_os_stealer11system_info15get_system_info17h3ba476074d20ddc3E` 以及钱包收集方法 `mac_os_stealer::wallets::collect_wallet_data` / `Wallets::collect_wallet_data`。
* **Ad-Hoc 临时签名与系统调用**：代码签名标志为 `flags=0x20002`（`adhoc=true`），签名标识 `mac_os_stealer-0063b5638896729d`，权限声明 `entitlements=[]`、证书链 `certs=[]`；导入 `_posix_spawnp`、`_posix_spawn_file_actions_adddup2`、`_posix_spawnattr_setpgroup` 与 `_sysctl`。
* **高价值目标路径与反分析字符串**：静态字符串表直接命中 `Google/Chrome/Default`、`Firefox/Profiles`、`BraveSoftware/Brave-Browser/Defaul`、`Passwords/Local Extension Settings` 及 `Exodus`、`Ledger Live`、`Guarda`、`Coinomi` 等钱包目录；反分析字符串含 `VM Check`、`Debugger Check Result:`、`killall` 与本地测试回环地址 `127[.]0[.]0[.]1:3030`；明文仅含 Rust 工具链文档链接 `hxxps://docs[.]rs/getrandom#nodejs-es-module-support`，未硬编码外连 C2 与逐字 UI 弹窗文本。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 MalwareBazaar 捕获样本静态实证与原调研档案整理）。
* **真实下载样本**：
  * MalwareBazaar 捕获样本 `crypto-win`｜SHA-256：`dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d`｜本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/Banshee_dea72cdd7c9d_dea72cdd7c9dfc49f0a19581086c8e6e99b000dc33f461ece8b9f37c1bd7068d.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_dea72cdd7c9dfc49.macho`（原归档目录 `corpus/samples/unpacked/dea72cdd7c9dfc49/` 与 `corpus/samples/raw/`）。
