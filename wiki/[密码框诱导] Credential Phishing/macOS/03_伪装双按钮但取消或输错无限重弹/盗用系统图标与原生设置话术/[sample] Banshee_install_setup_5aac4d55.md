# [sample] Banshee Stealer 安装包伪装与 30 秒高频假系统密码框样本（install_setup_v1.2.0.dmg / 5aac4d55）

* **攻击类型**：密码框诱导 · macOS 假系统设置密码框循环逼迫、静音掩护与 TCC 重置窃密（Banshee 家族）
* **活跃时间与地区**：2024-11（Objective-See 标杆归档分析）至 2026-12（关联活跃变体跟踪） · 地区未披露 · 归档包 `Banshee.zip`（`653,296` 字节，含 19 个归档成员，其中 15 个为 Objective-C 源码工程文件及 1 个 `471,953` 字节的 `install_setup_v1.2.0.dmg` 载荷；原报告另关联未签名 Mach-O `banshee` `920,200` B 及 2026-12-03 活跃在野变体 `Chrome_6.53_f3309b78a408.macho`）。
* **涉事软件与样本**：恶意家族 `Banshee`；伪装载体 `install_setup_v1.2.0.dmg`、`banshee`（及同源在野变体 `Chrome_6.53_f3309b78a408.macho`，SHA-256 前缀 `f3309b78a408`，伪装 Chrome 6.53 客户端）；弹窗标题冒充 `"System Preferences"`；工程源码模块 `main.m`、`System.m`、`Controller.m`、`AntiVM.m`、`Wallets.m`、`Browsers.m`、`Sender.m` 及临时脚本 `/tmp/tempAppleScript.scpt`；目标资产 `login.keychain-db`、Safari `Cookies.binarycookies` 及 `Exodus`、`Electrum`、`Ledger Live`、`MetaMask`、`Coinbase`、`Phantom`、`Binance`、`Atomic Wallet` 等 8 类加密钱包；SHA-256 `5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972`（归档内 `install_setup_v1.2.0.dmg` SHA-256 前缀 `1dcf3b60...`）；本地样本总库路径 `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_5aac4d558554a895.zip`（原磁盘路径 `无障碍权限诱导攻击/datasets/mac/malware/objective_see/Banshee.zip`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒安装映像投递与虚拟机检测

* **行为序列与强迫交互**：
  1. 攻击者以 `install_setup_v1.2.0.dmg` 等常规软件安装包形态分发（关联在野变体亦采用 `Chrome_6.53` 等伪装名称），诱导受害者挂载磁盘映像并手动运行以绕过 Gatekeeper。
  2. 运行后立即执行 `AntiVM.m` 反虚拟机检查，同时通过 `System::collectSystemInfo` 与 `System::getIP` 采集主机硬件环境与网络 IP 信息。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：听觉屏蔽静音掩护与假「System Preferences」密码框初态弹出

* **行为序列与强迫交互**：
  1. 在触发密码弹窗与后台指令前后，木马显式调用 AppleScript 音量控制指令将主机输出静音（`set volume with output muted`），避免异常弹窗音效或系统报错提示音引起受害者警觉。
  2. 随后调用 `System::getMacOSPassword` 与 `System::executeAppleScript` / `System::runAppleScriptWithPath` 经临时脚本 `/tmp/tempAppleScript.scpt` 弹出标题冒充 `"System Preferences"` 的假系统更新密码框，要求输入开机密码。
  3. 在同类 macOS 序列中，初次弹窗常刻意保留「取消」与「好/OK」双按钮以模拟原生 `SecurityAgent` 认证框降低受害者戒心（注：本归档内 `install_setup_v1.2.0.dmg` 为 zlib 压缩流形态，以下逐字话术源自原档案记录的 `System.m` / `/tmp/tempAppleScript.scpt` 家族分析，截图为同序列真实界面参照）。
* **真实诱骗原话 / 界面文案**：

> **【`System.m` / `/tmp/tempAppleScript.scpt` 假系统设置密码框原话（家族文档记录）】**
> * 标题：`"System Preferences"`（系统偏好设置）
> * 正文：`"To launch the application, you need to update the system settings \n\nPlease enter your password."`（要启动该应用程序，您需要更新系统设置。请输入您的密码。）

![阶段 2 实景（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：执行解包 Mach-O `11aa6eec_banshee` 并通过反虚拟机/俄语检测后，真实弹出标题为 `System Preferences`、保留 `Cancel` 与 `OK` 按钮的假系统设置更新密码框](../../../../assets/samples/macos/5aac4d558554_sequoia_ai_step1.png)

#### 阶段 3：30 秒高频死循环重弹与本机口令验真

* **行为序列与强迫交互**：
  1. 弹窗脚本配置系统警告图标（`with icon caution`）、隐藏输入（`with hidden answer`），并将超时参数设为 `giving up after 30`，以每 30 秒一次的高频节奏循环重弹压迫用户。
  2. 当受害者点击取消、留空或输入虚假密码时，木马调用本地目录服务命令 `dscl /Local/Default -authonly` 校验口令真伪，校验失败后持续重弹报错提示迫使用户交出真实开机密码，并将通过校验的密码回存至全局符号 `_SYSTEM_PASS`。
* **真实诱骗原话 / 界面文案**：

> **【递进验密报错界面文案（同序列参照截图实景）】**
> * `"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景 1（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：输入错误密码 `wrong123` 提交后，`dscl /Local/Default -authonly` 返回 `-14090 (eDSAuthFailed)`，立即在原位重新弹出完全相同的假密码框](../../../../assets/samples/macos/5aac4d558554_sequoia_ai_step2.png)

![阶段 3 实景 2（本机 macOS 15.8.3 Sequoia 真机 AI 交互实拍）：点击 `Cancel` / 按 `Esc` 触发 `User canceled. (-128)` 后同样被捕获并立即强迫重弹同款 `System Preferences` 密码框，无法通过取消退出](../../../../assets/samples/macos/5aac4d558554_sequoia_ai_step3.png)

#### 阶段 4：隐私权限重置、钥匙串与 8 类加密钱包窃密外传

* **行为序列与强迫交互**：
  1. 获密后，木马借助 `tccutil reset` 相关控制逻辑辅助重置隐私授权状态，消除后续访问受保护目录的阻拦。
  2. 由 `System::dumpKeychainPasswords`、`System::fileGrab`、`Browsers.m`、`Wallets.m` 与 `Sender.m` 协同读取并打包 `login.keychain-db`、Safari 二进制 Cookie（`Cookies.binarycookies`）以及 `Exodus`、`Electrum`、`Ledger Live`、`MetaMask`、`Coinbase`、`Phantom`、`Binance`、`Atomic Wallet` 等 8 类加密钱包数据外传；操作完成后执行 `without output muted` 恢复系统音量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **工程源码模块与符号表骨架**：本地 `Banshee.zip`（`653,296` 字节，`magic 504b0304`）解包出 19 个成员，其中 15 个为 `Banshee/Source/` 下明文 Objective-C 源码（`main.m`、`System.m`、`Controller.m`、`AntiVM.m`、`Wallets.m`、`Browsers.m`、`Sender.m` 等），另含 `471,953` 字节 zlib 压缩流形态的 `Banshee/install_setup_v1.2.0.dmg`（`magic 78da6360`）。在未剥离符号表（`LC_SYMTAB` 含 3,092 个符号，链接 `CoreFoundation`）中直接检出核心窃密骨架符号：
  * 密码获取与存储：`__ZN6System16getMacOSPasswordEv`、全局符号 `_SYSTEM_PASS`
  * 脚本弹窗与执行：`__ZN6System18executeAppleScriptERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEE`、`__ZN6System22runAppleScriptWithPathEv`
  * 资产采集函数：`__ZN6System21dumpKeychainPasswordsEv`、`__ZN6System8fileGrabEv`、`__ZN6System17collectSystemInfoEv`、`__ZN6System5getIPEv`
* **AppleScript 强迫与静音原语（家族分析记录）**：通过 `display dialog` 与 `do shell script` 组合实现跨层弹窗与指令执行，附带 `with icon caution`、`with hidden answer`、`giving up after 30` 参数；配合 `set volume with output muted` / `without output muted` 屏蔽系统提示音、`dscl /Local/Default -authonly` 验密以及 `tccutil reset` 清理隐私授权记录。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无外部网页报告（本篇基于 Objective-See / Elastic Security Labs / MalwareBazaar 归档记录及本地落盘样本实证整理）。
* **真实下载样本**：
  * Objective-See 标杆归档 `Banshee.zip`｜SHA-256：`5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972`｜本地样本总库：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_5aac4d558554a895.zip`（原磁盘路径 `无障碍权限诱导攻击/datasets/mac/malware/objective_see/Banshee.zip`）。
