# [sample] macOS_FairyTale_SignedLSUIElement_a9a7a1c4（OSX.FairyTale 有效签名隐藏拼写检查器 SpellingChecker.app：LSUIElement 隐身与 AppleScript 提权）

* **攻击类型**：密码框诱导 · 滥用有效 Apple Developer ID 签名、`LSUIElement` 隐身及 `NSAppleScript` 系统管理员授权诱导（`OSX.FairyTale` 家族）
* **活跃时间与地区**：由安全厂商 SentinelOne 深度剖析并披露（报告《OSX.FairyTale — Adware Playing Malware》，本地收录自 `ObjectiveSee_Local` 样本库，归档 `FairyTale.zip`）；原文未披露具体发案日期、国家地区及定量感染规模。
* **涉事软件与样本**：
  * 伪装应用与包名：`SpellingChecker.app`（归档内路径 `FairyTale/SpellingChecker.app/Contents/MacOS/SpellingChecker`，`CFBundleName = SpellingChecker`，`CFBundleIdentifier = com.spelling.checker.Agent`）
  * 恶意家族：`OSX.FairyTale`
  * 签名证书与链：`Developer ID Application: Feliks Fedorovich (GH6658GP2D)`（完整携带 `Apple Certification Authority` 与 `Developer ID Certification Authority` 证书链，`signed = true`、`adhoc = false`、`entitlements = []`）
  * 隐身配置与形态：`Mach-O x86_64`（`magic = cffaedfe07000001`），`154,224` 字节（约 154 KB），`LSUIElement = True`（无 Dock 图标与主窗口）
  * 样本哈希与本地归档：
    * 主载荷 SHA-256：`a9a7a1c48cd1232249336749f4252c845ce68fd9e7da85b6da6ccbcdc21bcf66`
    * 归档包 SHA-256：`cfb21f1da54a47698f6d2ff8f4fac37371d930b106d98c44f2aaca60cfcf6a87`
    * 样本总库路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.FairyTale_a9a7a1c48cd1_FairyTale.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.FairyTale_a9a7a1c48cd12322.bin`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装实用工具投递与有效开发者签名穿透 Gatekeeper

* **行为序列与强迫交互**：
  1. 样本以 `FairyTale.zip` 分发，内含伪装成拼写检查增强工具的 `SpellingChecker.app`（Bundle ID 为 `com.spelling.checker.Agent`）。
  2. 该可执行文件持有有效的 Apple 开发者证书 `Developer ID Application: Feliks Fedorovich (GH6658GP2D)`，能够直接穿过 Gatekeeper 对未签名应用的拦截，对外呈现为正规签名小工具。
  3. 同时其在 `Info.plist` 中配置 `LSUIElement = True`，使进程启动后彻底从 Dock 栏与菜单栏隐身，无常规应用主窗口，用户在后台运行期间难以察觉。
* **真实诱骗原话 / 界面文案**：原文未披露投递引流页的具体文字文案。

![图 1：步骤 1（前置准入 · 持有有效 Apple Developer ID 开发者签名零拦截穿透 Gatekeeper）：本样本（`a9a7a1c48cd1`）借合法苹果开发者证书免除未签名警告，运行后直接进入模态假密码框索密阶段（画面实景：Objective-See What's Your Sign 签名核验实景：显示应用携带有效 Apple Developer ID 签名并通过公证（validly signed & notarized, Signer: Apple Dev-ID），零未签名拦截静默穿透 Gatekeeper）](../../../../assets/samples/macos/ref_lab_objsee_valid_apple_devid_signed.png)

#### 阶段 2：调用 `NSAppleScript` 触发真系统管理员授权弹窗

* **行为序列与强迫交互**：
  1. 启动后，程序通过原生 `NSAppleScript`（`executeAndReturnError:`）执行提权脚本（`do shell script ... with administrator privileges` 语义），直接调起 macOS 系统级管理员密码授权框，借「拼写检查器需要更新词典 / 修复权限」等伪装理由诱导用户输入开机管理员密码。
  2. Mach-O 符号表中的 `NSAppleScriptErrorNumber` 与 `NSAppleScriptErrorMessage` 表明，程序对用户点击「取消」或授权报错场景同样设置了分支处理逻辑。（注：AppleScript 脚本全文与逐字弹窗提示未在本次静态提取的字符串表中直接检出。）
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 原档案记录 `OSX.FairyTale` 家族在动态侧典型话术为「拼写检查器需要更新词典 / 修复权限，请输入管理员密码」，配合系统原生管理员授权框的密码输入域与「好 / 取消」按钮诱导授权。
>
> **【同行为序列实景参照界面英文文案】**
> * `"System Preferences wants to make changes. Type your password to allow this."`（“系统偏好设置”想要进行更改。键入您的密码以允许此操作。）

![图 2：步骤 2（核心密码框序列3 前置索密态 · 启动/安装首屏即弹 `System Preferences` 模态密码框）：`OSX.FairyTale` 在展示任何真实应用主界面之前先行弹出模态口令框，借安装初始化或安全组件校验名义套取开机密码（画面实景：灰色系统弹窗，橙色挂锁图标，提示 System Preferences wants to make changes. Type your password to allow this.，下方密码输入框与 OK 按钮。）](../../../../assets/samples/macos/ref_lab_jamf_syspref_single_ok_pwd.png)

#### 阶段 3：`NSTask` 外部命令执行、持久化与假损坏尾窗掩护

* **行为序列与强迫交互**：
  1. 提权完成后，载荷调用 `NSTask`（`exec:withArguments:toWait:result:error:`、`execA:withArguments:result:error:`）拉起外部命令，并结合 `_sysctl` 探测环境及硬件指纹、`_CFURLCopyFileSystemPath` 解析路径。
  2. 据 SentinelOne《OSX.FairyTale — Adware Playing Malware》报告与同族动态行为记录，提权后通常执行 `xattr` 剥离隔离标记、写入 `LaunchAgent`/Library 实现持久化、劫持浏览器主页注入广告并下载后续载荷。同行为序列在完成动作后常以伪造「应用已损坏建议推出映像」弹窗掩护退场。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![图 3：步骤 3（核心密码框序列3 退场掩护态 · 窃密完成后弹出假「应用已损坏建议推出映像」报错尾窗）：凭据收割完毕后主动弹出伪造损坏警告诱导用户自行推出 DMG 镜像，掩盖后台已完成静默窃密的事实（画面实景：深色系统警告弹窗，黄色三角图标，文案称 TinkaOTP 已损坏且无法打开、建议推出磁盘映像，并注明该磁盘映像从 www.virustotal.com 下载，含 Eject Disk Image 与 Cancel 按钮。）](../../../../assets/samples/macos/ref_lab_objsee_fake_damaged_alert.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 身份与有效签名元数据**：
  * 二进制形态：`x86_64` Mach-O（`magic = cffaedfe07000001`），体积 `154,224` 字节。
  * 代码签名：`CodeDirectory signing_id = com.spelling.checker.Agent`；证书链包含 `Apple Certification Authority`、`Developer ID Certification Authority` 与 `Developer ID Application: Feliks Fedorovich (GH6658GP2D)`（`signed = true`、`adhoc = false`、`entitlements = []`）。
  * 后台隐身属性：`LSUIElement = True`（无 Dock 图标的后台进程配置）。
* **关键 Objective-C 类、方法与系统 API 符号（Mach-O 符号表实测直出）**：
  * AppleScript 提权通道：`_OBJC_CLASS_$_NSAppleScript`、`executeAndReturnError:`、`_NSAppleScriptErrorNumber`、`_NSAppleScriptErrorMessage`
  * 外部命令执行封装：`_OBJC_CLASS_$_NSTask`、`exec:withArguments:toWait:result:error:`、`execA:withArguments:result:error:`
  * 环境探测与路径处理：`_sysctl`、`_CFURLCopyFileSystemPath`
* **静态提取边界**：
  * 二进制可见 URL 字符串仅为 Apple 签名与 plist 标准基础设施 URL（`hxxp://www[.]apple[.]com`、`hxxp://crl[.]apple[.]com`、`hxxp://ocsp[.]apple[.]com`）；具体 AppleScript 脚本文本、解码后命令及后续外联 C2 未在明文静态字符串中直接暴露。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为本地独立单包实样分析档案，原始归档未附外部网页 URL（档案提及 SentinelOne 报告《OSX.FairyTale — Adware Playing Malware》；库内关联主事件：`[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案`）。
* **真实下载样本**：
  * 样本来源池：`ObjectiveSee_Local`
  * 主载荷 SHA-256：`a9a7a1c48cd1232249336749f4252c845ce68fd9e7da85b6da6ccbcdc21bcf66`
  * 归档包 SHA-256：`cfb21f1da54a47698f6d2ff8f4fac37371d930b106d98c44f2aaca60cfcf6a87`
  * 样本总库归档路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/OSX.FairyTale_a9a7a1c48cd1_FairyTale.zip`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/OSX.FairyTale_a9a7a1c48cd12322.bin`
  * 本地解包实体路径：[SpellingChecker](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/a9a7a1c48cd12322/SpellingChecker)
  * 本地加密归档包（Objective-See，密码 `infect3d`）：[FairyTale.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/FairyTale.zip)
