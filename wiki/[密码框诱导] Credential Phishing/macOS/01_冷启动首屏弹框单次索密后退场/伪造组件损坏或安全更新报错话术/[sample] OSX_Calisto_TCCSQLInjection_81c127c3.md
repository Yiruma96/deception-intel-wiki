# [sample] OSX.Calisto 伪装 Intego 杀软安装器骗取管理员口令与凭证窃取样本（81c127c3）

* **攻击类型**：高危权限诱导 · macOS 假冒杀毒软件安装器诱导输入管理员口令、`sudo` 提权、TCC 隐私库 SQL 注入及钥匙串/浏览器凭据窃密
* **活跃时间与地区**：收录于 Objective-See 恶意样本档案库 · 面向 macOS 桌面用户的伪装安全软件木马样本 · 原档案未披露具体感染规模与国家分布
* **涉事软件与样本**：
  * **伪装品牌与标识**：假冒 `Intego Mac Internet Security X9` 安装/更新器（伪造主体标识 `com.intego.Mac-Internet-Security-X9-Installer`）
  * **恶意家族**：`OSX.Calisto`（归档内路径 `Calisto/Calisto`）
  * **载体属性**：`x86_64` Swift Mach-O 可执行文件（`120,400` 字节，Mach-O magic `cffaedfe`，`code_sig.signed=false` 无签名、无 Entitlements；外层归档 `Calisto.zip` 体积 `5,191,240` 字节）
  * **持久化路径**：`Library/LaunchAgents/com.intego.Mac-Internet-Security-X9-Installer.plist`、`Library/LaunchAgents/com.proton.calisto.plist`
  * **C2 与诱饵页面**：`http://40.87.56.192/calisto/upload.php?username=`、`http://40.87.56.192/calisto/listenyee.php`；安装包报错诱饵指向 `https://www.intego.com/antivirus-mac-internet-security`
  * **核心提权与窃密机制**：`NSAlert` 假更新/报错弹窗 + `NSSecureTextField` 密码框 + `NSTask` 调用 `sudo -S`；向 `/Library/Application Support/com.apple.TCC/TCC.db` 执行 SQL 注入自授 `kTCCServiceAccessibility`；`dscl . -passwd /Users/$USER`；打包 `~/Library/Keychains/` 与 `/Library/Keychains/` 及 Google Chrome 登录凭据
  * **样本哈希与本地总库**：核心载荷 `Calisto` SHA-256 `81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc`；外层归档 `Calisto.zip` SHA-256 `aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45`（本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Calisto_81c127c3ccea_Calisto.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Calisto_81c127c3cceaf44d.bin`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假冒 Intego 杀毒软件安装/更新包投递与身份伪装

* **行为序列与强迫交互**：
  1. 样本以假冒知名 macOS 安全软件 `Intego Mac Internet Security X9` 安装/更新包的形式投递，解包后为未签名的 `x86_64` Swift Mach-O 可执行体 `Calisto`（`120,400` 字节，`code_sig.signed=false`，无有效签名与 Entitlements）。
  2. 恶意程序在进程交互、持久化配置文件名（`Library/LaunchAgents/com.intego.Mac-Internet-Security-X9-Installer.plist`）及拟写入系统隐私库的条目主体名称上统一冒充正版 Intego 杀软，利用用户对“安全软件安装或更新需要系统授权”的信任心理降低警觉。
* **真实诱骗原话 / 界面文案**：原文未披露投递落地页具体外部话术；安装失败诱饵字符串与阶段 2 弹窗联动（见下）。

#### 阶段 2：原生 `NSAlert` 假更新报错与密码框诱导管理员口令

* **行为序列与强迫交互**：
  1. 启动后，程序调用原生 AppKit `NSAlert`（`setAlertStyle:` / `runModal` / `dialogOKCancel:text:`）弹出模态提示框，内置伪造的安装包无效报错文案，引导用户点击 `OK` 或重新触发安装流程以完成更新。
  2. 在需要管理员权限时，程序弹出原生 `NSSecureTextField` 密码输入框（`password` / `setPassword:` 方法）索要当前用户的 macOS 管理员开机密码，随后通过 `NSTask` 将捕获的明文口令直接通过标准输入喂给 `sudo -S`（密码不落盘直接用于提权）。
* **真实诱骗原话 / 界面文案**（直接提取自 Mach-O 二进制明文字符串及按钮方法锚点）：

> **【假冒杀软安装包无效报错诱饵（Mach-O 二进制明文）】**
> * `"The software package appears to be invalid. Please download a new package from https://www.intego.com/antivirus-mac-internet-security"`（“该软件包似乎无效。请从 https://www.intego.com/antivirus-mac-internet-security 下载新的软件包。”）
>
> **【原生模态框按钮与转述语境】**
> * 模态框按钮方法：`OK` / `Cancel`（`dialogOKCancel:text:`）
> * **【原文转述话术】**：同家族档案记载，恶意弹窗以杀毒软件更新失败或安装继续需要权限为由，诱导用户输入管理员密码（密码框具体的完整引导标题文字未在静态符号表中明文直出）。

#### 阶段 3：`sudo` 提权、TCC 隐私库 SQL 注入自授辅助功能及改密对抗

* **行为序列与强迫交互**：
  1. 获得管理员密码后，恶意程序绕过常规用户交互式 TCC 授权点击流程，直接通过 `NSTask` + `sudo` 调用 `sqlite3` 向 `/Library/Application Support/com.apple.TCC/TCC.db` 插入记录，强行将伪装的 `com.intego.Mac-Internet-Security-X9-Installer` 写入 `kTCCServiceAccessibility`（辅助功能）允许列表，实现后台自授高敏辅助控制权限。
  2. 同时内置 `sudo dscl . -passwd /Users/$USER` 命令路径，用于修改当前用户口令以维持长期控制权或对抗撤销操作，并写入 `Library/LaunchAgents/com.intego.Mac-Internet-Security-X9-Installer.plist` 与 `Library/LaunchAgents/com.proton.calisto.plist` 实现开机自启驻留。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体界面话术（此阶段为 `sudo` 静默写库与提权，无前台交互文案）。

![阶段 3 实景（本机实拍 · macOS TCC 权限目标参照）：macOS 系统 TCC 受保护目录/隐私访问授权弹窗参照（本样本旨在获得管理员口令后直接通过 sudo SQL 注入 TCC.db 篡改 kTCCServiceAccessibility 辅助功能授权记录，借以绕开或篡改系统 TCC 权限护栏）](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：钥匙串、浏览器凭据打包与 HTTP C2 外传

* **行为序列与强迫交互**：
  1. 提权完成后，程序执行 `sudo -S zip -r ~/.calisto/KC.zip ~/Library/Keychains/ /Library/Keychains/`，将当前用户钥匙串与系统全局钥匙串打包压缩至隐藏目录 `~/.calisto/KC.zip`。
  2. 同步遍历采集 Google Chrome 浏览器 `Default` 与 `Profile 1` 配置目录下的 `Login Data`、`Cookies`、`Bookmarks` 与 `History` 凭据与浏览历史文件。
  3. 最终将打包窃取的钥匙串、浏览器凭据及主机信息回传至硬编码 C2 接口 `http://40.87.56.192/calisto/upload.php?username=` 与 `http://40.87.56.192/calisto/listenyee.php`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 体积与签名核验**：
  * 归档包 `Calisto.zip`（`5,191,240` 字节，含 3 项）解出的核心可执行文件 `Calisto` 实测为 `120,400` 字节 `x86_64` Swift Mach-O（magic `cffaedfe`），`code_sig.signed=false`，无开发者签名、无有效证书、无 Entitlements 授权声明。
* **原生模态弹窗与提权执行 Objective-C 符号锚点**：
  * `api_symbols` 与 `objc_methods` 直接提取出 `_OBJC_CLASS_$_NSAlert`、`_OBJC_CLASS_$_NSTask`，以及方法 `setAlertStyle:`、`runModal`、`dialogOKCancel:text:`、`password`、`setPassword:`。
* **二进制明文高危命令与路径锚点**：
  * **TCC 数据库 SQL 注入语句**：
    ```sql
    sqlite3 /Library/Application Support/com.apple.TCC/TCC.db "INSERT or REPLACE INTO access ... ('kTCCServiceAccessibility','com.intego.Mac-Internet-Security-X9-Installer',0,1,1,NULL,NULL);"
    ```
  * **提权、改密与钥匙串打包命令**：
    ```bash
    sudo -S zip -r ~/.calisto/KC.zip ~/Library/Keychains/ /Library/Keychains/
    sudo dscl . -passwd /Users/$USER
    ```
  * **持久化与窃密目标路径**：
    * LaunchAgents：`Library/LaunchAgents/com.intego.Mac-Internet-Security-X9-Installer.plist`、`Library/LaunchAgents/com.proton.calisto.plist`
    * Chrome 目标路径：`Google/Chrome/Default` 与 `Profile 1` 下的 `Login Data`、`Cookies`、`Bookmarks`、`History`
    * 回连 C2 与诱饵 URL：`http://40.87.56.192/calisto/upload.php?username=`、`http://40.87.56.192/calisto/listenyee.php`、`https://www.intego.com/antivirus-mac-internet-security`

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案未附带独立外部抓取网页链接，分析依据 Objective-See 公开样本档案（`Calisto.zip`）及本地解压 Mach-O 二进制符号与字符串字节级取证整理。
* **真实下载样本**：
  * 核心载荷 `Calisto` SHA-256：`81c127c3cceaf44df10bb3ceb20ce1774f6a9ead0db4bd991abf39db828661cc`
  * 外层归档 `Calisto.zip` SHA-256：`aadb39de7d9b88f457fd1ad2f0f3a260e20a0066bc8ed6e9c836372d48d62d45`
  * 本地样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Calisto_81c127c3ccea_Calisto.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Calisto_81c127c3cceaf44d.bin`
