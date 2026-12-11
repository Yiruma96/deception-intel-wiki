# [事件] Banshee macOS窃密器复用Apple XProtect加密算法规避检测

* **攻击类型**：macOS 信息窃密器（Infostealer） / 假系统设置密码框凭证钓鱼（Fake System Password Dialog）与双平台恶意软件分发
* **活跃时间与地区**：2024 年 7 月 18 日作者 `@kolosain` 创建 Telegram 频道以 `$2,999` 发售 Banshee；8 月 13–15 日账号 `@0xe1` 在 XSS 与 Exploit 地下论坛以 `$1,500/月`（后标价 `$3,000/月`）作为 Stealer-as-a-Service 推广；9 月 26 日 Check Point Research 首次捕获引入 Apple XProtect 字符串加密的新变种，在 VirusTotal 保持 0 检出超过 2 个月；10 月 18–21 日、10 月 31 日、11 月 3 日通过 GitHub 发起三波集中投毒（累计观测 26+ 起新版本分发活动）；11 月 23 日源码在 XSS 论坛泄露、次日关闭公开服务，但仍于 12 月持续通过仿冒网站传播，2025 年 1 月 9 日由 Check Point Research 公开披露 · 覆盖全球 macOS 用户（早期版本检测并跳过 `ru` 俄语环境，2024 年 9 月后新版移除语言限制）
* **涉事软件与样本**：
  * **伪装载体与安装包**：`Software_Installation_Tool.v3.2.zip`（内含 `Setup_V3.2.dmg` / `Setup`）、`Setup_V3.0.dmg`、`install_setup_v1.2.0.dmg`、`Soft.Install.v1.4.zip`（内含 `Installer.dmg` / `Installer`）、`Telegram.dmg`、`TradingView.dmg`、`MediaKIT.dmg`、`Contract.dmg`，以及仿冒 Chrome、Zegent、Parallels、Solara、CryptoNews 等；运行期弹窗冒充 `System Preferences`（Windows 同源投毒包 `Project_v1.2.0.zip`、`ExtraModes_v1.6.zip` 投递 Lumma Stealer）。
  * **分发链接与钓鱼域名**：`hxxps://github[.]com/ArvendraChhonkar/todo/releases/download/macosandwindows/install_setup_v1.2.0.dmg`、`hxxp://api7[.]cfd/testet123t/`（`Telegram.dmg`）、`hxxps://coincapy[.]com/zx/`（`TradingView.dmg`）、`hxxps://fotor[.]software/MediaKIT`、`hxxps://fotor[.]software/MacOS/Collaboration`
  * **C2 与活动标识（`BUILD_ID`）**：`41[.]216[.]183[.]49`（`hxxp://41[.]216[.]183[.]49/api/send/`）、`45.142.122[.]92`（`http://45.142.122[.]92/send/`）；Campaign ID：`7hsaHicTxe25WLb38j6RTPZfJDmkIB`、`K1WDRRD8E2dHM7i2WFSHyN4DKG3v7q`、`KAriWgOCQrqvyRSnPOnaE6UUBWjELA`
  * **SHA-256 哈希**：
    * 归档与 DMG：`cdfbcb3d850713c49d451b3e80fb8507f86ba4ad9385e083c2a2bf8d11adc4fb`、`1dcf3b607d2c9e181643dd6bf1fd85e39d3dc4f95b6992e5a435d0d900333416`、`d8ecc92571b3bcd935dcab9cdbeda7c2ebda3021dda013920ace35d294db07be`
    * Banshee Mach-O 样本：`00c68fb8bcb44581f15cb4f888b4dec8cd6d528cacb287dc1bdeeb34299b8c93`、`ce371a92e905d12cb16b5c273429ae91d6ff5485dda04bfedf002d2006856038`、`d04f71711e7749a4ff193843ae9ce852c581e55eaf29b8eec5b36c4b9c8699c2`、`11aa6eeca2547fcf807129787bec0d576de1a29b56945c5a8fb16ed8bf68f782`
    * 本地关联实样：`5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972`（本地总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_5aac4d558554a895.zip`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：预热仓库与 User-Agent 分流引流

* **行为序列与强迫交互**：
  1. **恶意 GitHub 仓库集群预热**：攻击者提前约两周批量创建空仓库并刷入 10–30 个 Star 营造可信度；在 10 月 18–21 日（9 个仓库）、10 月 31 日及 11 月 3 日三波集中更新 `README`，冒充 Adobe 等图像/视频编辑软件破解版或工具包，并将受害者引流至 `github.io` 页面点击下载。
  2. **双平台与纯 macOS 钓鱼页精准分流**：GitHub 活动同时挂出 Windows（Lumma Stealer）与 macOS（Banshee Stealer）下载按钮；12 月 3 日的仿冒 Telegram 聊天钓鱼站则通过前端 JS 校验 `navigator.userAgent`，仅向非移动端的 `Macintosh` 访问者展示恶意 DMG 安装说明与下载链接（`mac.html`），移动端重定向至 `mobile.html`，Windows/Linux 访问者不展示下载链接，同时通过 `sendNotification.php` 上报访客系统、国家与 IP。
* **真实诱骗原话 / 界面文案**：

> **【GitHub 跳转页下载按钮文案】**
> * `"Download for macOS"`（直译：「下载 macOS 版」）
> * `"Download for Windows"`（直译：「下载 Windows 版」）

#### 阶段 2：无密码 DMG 投递与 XProtect 同源算法免杀运行

* **行为序列与强迫交互**：
  1. 受害者下载并挂载未加密的 `.dmg` 磁盘映像（如 `install_setup_v1.2.0.dmg`、`Setup_V3.2.dmg`、`Installer.dmg`、`Telegram.dmg`），手动运行其中的 Mach-O 可执行文件（`Setup`、`Installer` 等）。
  2. 新版样本采用与 Apple macOS 自带反病毒引擎 XProtect Remediator 完全一致的字符串异或解密算法，将执行的 Shell 命令、浏览器路径、扩展 ID、钱包路径及 C2 地址全部密文存储，使样本在 VirusTotal 长期保持 0 检出。
  3. 进程启动后通过 `fork()` 派生子进程并执行 `killall Terminal` 关闭终端窗口，再调用 `setsid()` 转为后台守护进程、验证根目录 `rwx` 权限并将标准输入/输出重定向至 `/dev/null` 以隐藏运行痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段面向用户的界面话术。

![阶段 2 实景（报告原图）：VirusTotal 上新版 Banshee Mach-O 样本（ce371a92 与 00c68fb8）在复用 XProtect 字符串解密后呈现 0/65 与 0/64 零检出状态](../../../../assets/report_screenshots/p2_cred/research-checkpoint-com-e417e62970_600343c8.png)

#### 阶段 3：静音掩护与仿冒 System Preferences 假密码框强迫输入

* **行为序列与强迫交互**：
  1. 在采集数据与弹窗前后，恶意脚本先调用 `osascript -e 'set volume with output muted'` 将系统音量静音，避免异常系统提示音引起受害者警觉（结束后再恢复 `without output muted`）。
  2. 恶意程序调用 `osascript` 弹出带有警告图标、隐藏密码输入且设定 30 秒超时限制（`giving up after 30`）的模态输入框，标题伪装为系统原生 `"System Preferences"`，谎称启动应用前必须更新系统设置，迫使受害者交出 macOS 开机登录密码。
  3. 收集到密码后，样本立即调用本机目录服务命令 `dscl /Local/Default -authonly <user> <pass>` 验证口令真伪，部分版本将验证通过的明文口令落盘至 `/Users/<username>/password-entered` 并用于解锁系统钥匙串。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 System Preferences 系统设置更新密码弹窗】**
> * 标题：`"System Preferences"`（直译：「系统偏好设置」）
> * 正文：`"To launch the application, you need to update the system settings \n\nPlease enter your password."`（直译：「要启动该应用程序，您需要更新系统设置。\n\n请输入您的密码。」）

#### 阶段 4：TCC 重置、多维资产窃取与伪装报错退场

* **行为序列与强迫交互**：
  1. **系统与钥匙串窃取**：执行 `system_profiler SPSoftwareDataType SPHardwareDataType` 与 `curl -s api.ipify.org`（或 `freeipapi.com`）收集软硬件指纹和公网 IP 写入 `system_info.json`，并复制 `/Library/Keychains/login.keychain-db` 至临时目录下的 `Passwords/`。
  2. **浏览器、扩展与桌面钱包搜刮**：遍历 Chrome、Firefox、Brave、Edge、Vivaldi、Yandex、Opera、OperaGX 的历史记录、Cookie 与登录凭证，搜刮约 100 款加密货币钱包扩展及 `authenticator.cc`（2FA 扩展），以及 Exodus、Electrum、Coinomi、Guarda、Wasabi、Atomic、Ledger 等桌面钱包。
  3. **AppleScript 隐私文件采集与 TCC 重置**：向 `/tmp/` 写入 AppleScript 采集 Safari `Cookies.binarycookies`、Apple Notes 数据库（`NoteStore.sqlite`）及 Desktop/Documents 下小于 51,200 字节的 `.txt`、`.docx`、`.rtf`、`.doc`、`.wallet`、`.keys`、`.key` 文件；若执行受阻，最多重试 30 次并在每次重试时调用 `tccutil reset AppleEvents` 重置自动化授权状态。
  4. **伪装不兼容报错退场与外传**：将临时目录用 `ditto`/ZIP 打包、以 `BUILD_ID` 异或加密并 Base64 编码封装进 `output.json`（`data` 字段），经 `curl -X POST -H "Content-Type: application/json"` 回传至 Django/FastAPI 中继及 C2 服务器；同时弹出虚假系统报错框误导受害者以为软件不兼容当前系统。
* **真实诱骗原话 / 界面文案**：

> **【伪装系统不兼容报错退场弹窗】**
> * 标题：`"System Error"`（直译：「系统错误」）
> * 正文：`"This system does not support running this application."`（直译：「此系统不支持运行此应用程序。」）
> * 按钮：`"OK"`（直译：「好」）

---

### 真实样本静态逆向与代码对抗特征

* **XProtect 同源字符串解密算法（Check Point Research 逆向还原）**：
  * 核心循环逐字节按 `(encr_key >> ((i * 8) & 0x38) & 0xFF) ^ encrypted[i]` 解密内置密文并截断 `\x00`，与 macOS `XProtect Remediator` 解密内置 YARA 规则的汇编逻辑完全同源。

![逆向实景（报告原图）：Banshee Stealer（左）与 macOS XProtect Remediator 二进制（右）的相同字符串解密循环反汇编对比](../../../../assets/report_screenshots/p2_cred/research-checkpoint-com-e417e62970_4402c8e3.png)

* **核心系统交互与对抗命令特征**：
  * **假密码弹窗命令**：`osascript -e 'display dialog "To launch the application, you need to update the system settings \n\nPlease enter your password." with title "System Preferences" with icon caution default answer "" giving up after 30 with hidden answer'`
  * **本地口令校验与静音掩护**：`dscl /Local/Default -authonly <user> <pass>`、`osascript -e 'set volume with output muted'`、`tccutil reset AppleEvents`
  * **反分析与进程隐匿**：调用 `sysctl` 检测调试器、`system_profiler SPHardwareDataType | grep 'Model Identifier'` 检查 `Virtual` 虚拟机特征；新版通过两次 `fork()` + `setsid()` + `killall Terminal` 脱离终端与调试器附加。
* **本地实样 `5aac4d558554` 静态符号实证**：
  * 本地归档 `Banshee.zip`（653,296 字节）包含未剥离 C++ 工程源码（`main.m`、`System.m`、`Controller.m`、`AntiVM.m`、`Wallets.m`、`Browsers.m`）及压缩载荷 `install_setup_v1.2.0.dmg`；符号表（`LC_SYMTAB` 3,092 个符号）直接导出 `__ZN6System16getMacOSPasswordEv`、`_SYSTEM_PASS`、`__ZN6System18executeAppleScript...`、`__ZN6System22runAppleScriptWithPathEv`、`__ZN6System21dumpKeychainPasswordsEv`、`__ZN6System8fileGrabEv`、`__ZN6System17collectSystemInfoEv` 与 `__ZN6System5getIPEv`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Check Point Research: Banshee Stealer Stole Code From macOS XProtect](https://research.checkpoint.com/2025/banshee-macos-stealer-that-stole-code-from-macos-xprotect)
  * [Elastic Security Labs: Deconstructing BANSHEE Infostealer](https://www.elastic.co/security-labs/threat-command/beyond-the-wail)
* **真实下载样本**：
  * SHA-256：`5aac4d558554a895e260fcf9f2bb3b8ea450d114bb932a06e9a4f8c1318ba972` ｜ 本地总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/Banshee_5aac4d558554a895.zip`
