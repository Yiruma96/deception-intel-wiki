# [sample] CrashStealer 仿冒苹果系统崩溃报告进程（com.apple.crashreporter）窃密样本（a1966a6d）

* **攻击类型**：高危权限诱导 · macOS 伪造系统诊断进程诱导授予 TCC「完全磁盘访问」及凭据窃取
* **活跃时间与地区**：收录自 Objective-See 恶意软件归档库 · 面向 macOS（Apple Silicon `arm64`）用户
* **涉事软件与样本**：伪装进程与二进制名 `CrashReporter`（归档内路径 `CrashStealer/CrashReporter`）；伪造签名标识 `CodeDirectory signing_id=com.apple.crashreporter`（Ad-Hoc 临时签名，`certs=[]`，无 Apple 证书链与 Entitlements）；恶意家族 **CrashStealer**；投递容器 `CrashStealer.zip`（SHA-256 `7573484e8d7ddd6b8a36641c9ffb4d3f038c400c88b2a8c44461ff5bfca28aa6`，体积 `15,430,091` 字节，内含 `CrashStealer/CrashReporter`、`CrashStealer/readme.txt` 与 `CrashStealer/Werkbit.dmg`）；核心 Mach-O `arm64` 载荷体积 `3,190,128` 字节（约 `3.19 MB`，magic `cffaedfe`），SHA-256 `a1966a6d6f54a025f30d55571d21d6537977ca73ffa734c13494b9c806cd7007`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/CrashStealer_a1966a6d6f54_CrashStealer.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CrashStealer_a1966a6d6f54a025.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：容器投递与系统崩溃报告进程伪装

* **行为序列与强迫交互**：
  1. 样本以 `CrashStealer.zip` 压缩归档形式分发（总计 `15,430,091` 字节），内部包含独立 `arm64` Mach-O 可执行文件 `CrashReporter`（`3,190,128` 字节）、伴随容器 `Werkbit.dmg` 以及指向 Jamf CrashStealer 公开分析文章的 94 字节说明文件 `readme.txt`。
  2. `CrashReporter` 二进制采用 Ad-Hoc 临时签名，无任何 Apple 官方证书链及沙箱 Entitlements，却在 `CodeDirectory` 中直接将 `signing_id` 伪造为苹果核心系统诊断服务名 `com.apple.crashreporter`，在文件命名、进程名称及签名标识层面冒充系统崩溃报告器诱使受害者执行。
* **真实诱骗原话 / 界面文案**：原文与样本静态字节未披露投递落地页具体话术。

![阶段 1 实景（同平台 macOS 机制参照）：Jamf Threat Labs 披露的同类 macOS 系统维护/磁盘清理话术跨应用诱骗流程参照（非本样本独立实拍）](../../../../assets/samples/macos/ref_lab_jamf_reclaim_disk_3step_flow.png)

#### 阶段 2：模态权限引导弹窗构造与交互阻塞

* **行为序列与强迫交互**：
  1. 二进制内置专用 Objective-C 弹窗辅助类 `_PermDialogHelper`，调用 `showDialog`、`setAlertStyle:` 与 `setAccessoryView:` 构造带有自定义辅助视图的警告风格弹窗。
  2. 程序通过 `runModal` 阻塞用户交互等待响应（并配套实现 `abortModal` 控制关闭），诱导主题聚焦于向系统申请「完全磁盘访问（Full Disk Access）」权限；同时符号表导入了 `NSAlert` 与 `NSSecureTextField`，具备进一步展示模态密码/凭据输入框的底层控件能力。
* **真实诱骗原话 / 界面文案**：

> **【样本二进制实测提取界面关键词（完整引导句因字符串隐藏/混淆未静态恢复）】**
> * `"Full Disk Access..."`（完全磁盘访问……）

#### 阶段 3：跳转系统设置诱导授予 TCC「完全磁盘访问」权限

* **行为序列与强迫交互**：
  1. 由于样本自身不具备任何系统 Entitlements，无法直接读取受 macOS TCC（Transparency, Consent, and Control）机制保护的用户敏感目录。
  2. 攻击者通过模态引导弹窗配合 `NSWorkspace` 接口跳转至 macOS「系统设置 > 隐私与安全性 > 完全磁盘访问」面板，诱导受害者手动为伪装的 `CrashReporter` 勾选授权，从而绕过文件选择器限制，获得跨目录永久文件读取能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同平台 macOS 机制参照）：macOS TCC 受保护目录系统权限授权弹窗参照](../../../../assets/samples/macos/ref_lab_darktrace_tcc_folder_prompt.png)

#### 阶段 4：数据库静默备份、属性清理与网络外传

* **行为序列与强迫交互**：
  1. 获取磁盘访问权限后，载荷调用 `_sqlite3_open_v2`、`_sqlite3_backup_init` 与 `_sqlite3_backup_step` 直接打开并备份浏览器及系统 SQLite 数据库，配合 `ImageIO` 处理图像/截屏资源，同时利用 `getxattr`、`setxattr`、`removexattr` 读写或清理文件扩展属性。
  2. 窃密进程通过 `_posix_spawn` 与 `_execve` 拉起子进程，并调用 `libcurl`（`_curl_easy_init`、`_curl_easy_perform`）将收集的数据外传至远程服务端；同时引入 `_dlopen` 与 `_sysctl` 执行运行环境探测与反分析。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **伪造系统签名与容器结构**：
  * 归档内核心二进制 `CrashReporter` 为 `arm64` Mach-O（magic `cffaedfe`，`3,190,128` 字节）；`code_sig.signing_id=com.apple.crashreporter`，但 `certs=[]` 且无 Entitlements，属于典型的无证书链 Ad-Hoc 系统进程名冒充。
  * 归档尚包含未展开分析的第三成员 `Werkbit.dmg` 及 `readme.txt`（仅含公开分析链接 `https://www.jamf.com/blog/crashstealer-macos-infostealer-analysis/`）。
* **Mach-O 符号表与框架引用锚点**：
  * **弹窗与 UI 交互类/控件**：ObjC 类 `_PermDialogHelper`（`showDialog`、`runModal`、`setAlertStyle:`、`setAccessoryView:`、`abortModal`）、`NSAlert`、`NSSecureTextField`、`NSWorkspace`；
  * **数据库与窃密外传符号**：`_sqlite3_open_v2`、`_sqlite3_backup_init`、`_sqlite3_backup_step`、`_curl_easy_init`、`_curl_easy_perform`、`ImageIO`；
  * **进程与系统对抗符号**：`_posix_spawn`、`_execve`、`getxattr`、`setxattr`、`removexattr`、`_dlopen`、`_sysctl`；
  * **字符串与框架边界**：明文串命中 `/System/Library/Frameworks/Security.framework/Versions/A/Security`、`Full Disk Access...`、`http://` / `https://` 前缀及 `www.apple.com` DTD；C2 具体域名因字符串加密/隐藏未在静态层明文暴露。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Jamf Threat Labs: CrashStealer macOS Infostealer Analysis（样本归档内 `readme.txt` 关联分析链接）](https://www.jamf.com/blog/crashstealer-macos-infostealer-analysis/)
* **真实下载样本**：
  * 核心 Mach-O SHA-256：`a1966a6d6f54a025f30d55571d21d6537977ca73ffa734c13494b9c806cd7007`（外层归档 `CrashStealer.zip` SHA-256：`7573484e8d7ddd6b8a36641c9ffb4d3f038c400c88b2a8c44461ff5bfca28aa6`）
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/CrashStealer_a1966a6d6f54_CrashStealer.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/CrashStealer_a1966a6d6f54a025.bin`
* [CrashStealer faking Apple's crash reporter | Santa Advent 2026 Day 5 - North Pole Security](https://northpole.security/advent/2026/5)
* [Help Net Security — New macOS Malware (CrashStealer) Steals Passwords by Posing as Apple's Crash-Reporting Tool (Jamf Threat Labs)](https://www.helpnetsecurity.com/2026/07/14/crashstealer-macos-infostealer-password-theft)
* [CrashStealer macOS Malware Uses Meeting-PIN Gated Notarized Dropper Werkbit.app to Pass Gatekeeper Checks - The Hacker News](https://thehackernews.com/2026/07/crashstealer-macos-malware-uses.html)
* [New macOS Malware Exploits Legitimate Apple Developer ID & Notarized 'Werkbit Setup' DMG to Deliver CrashStealer via GitHub API - Infosecurity Magazine](https://www.infosecurity-magazine.com/news/macos-malware-apple-crash-reporter)
* [CrashStealer Attack Path Analysis: Exploiting Apple Notarization via Werkbit.app, Self-Resigning Persistence & AES-GCM Exfiltration - Aviatrix](https://aviatrix.ai/threat-research-center/crashstealer-macos-malware-uses-notarized-dropper-to-pass-gatekeeper-checks)
* [This Fake Apple App (CrashStealer) Can Unlock Your Mac's Password Vault - Malwarebytes](https://www.malwarebytes.com/blog/threat-intel/2026/07/this-fake-apple-app-can-unlock-your-macs-password-vault)
