# [sample] macOS_UrgentReportFinal_2025Dec_BusinessLureDMG_667e278e（商务紧急报告伪装 DMG 封装假 PDF 查看器 `PDF.viewer.app` 弹窗窃密实样剖析）

* **攻击类型**：密码框诱导 · 商务文档名称伪装 DMG + 假 `PDF.viewer.app` 派生 `osascript` 仿「System Preferences」密码框窃密
* **活跃时间与地区**：2025-12-08（MalwareBazaar 首次捕获记录） · 面向企业 macOS 办公用户 · 原归档定量指标为外层投递 DMG `2,834,592` 字节（`2.83 MB`，解压后 `3.91 MB`），内层应用包 `PDF.viewer.app` 含 `3` 个 Mach-O 二进制文件
* **涉事软件与样本**：
  * **恶意家族**：`BusinessLure-DMG`（本地静态行为串命中 `dumpKeychainPasswords`、`collectWalletData` 与 `/tmp/tempAppleScript[.]scpt` 等 macOS `osascript` 窃密器共性特征；原归档曾关联 `MetaStealer` 母事件，但仅凭本地静态字节无法做唯一家族归因）
  * **伪装应用与包标识**：伪装交付文件 `Urgent_report_final.dmg`（本地落盘实体为 `<sha256>.dmg`，原始交付名来自原归档记录）；内层应用包 `PDF.viewer.app`，`CFBundleIdentifier` 为 `JTI.PDF-viewer`，`CFBundleName` 与 `CFBundleExecutable` 均为 `PDF.viewer`（版本 `1.0`，`LSMinimumSystemVersion = 15.7`，`LSUIElement = false`）
  * **签名状态**：本地静态字节未提取到代码签名证书（`certs` 为空；公证状态未在本地字节中核验）
  * **外联与 C2 命中串**：`hxxps://195[.]24[.]236[.]129/upload`（上传接口），以及出口 IP 查询接口 `hxxps://api[.]ipify[.]org/?format=json`、`hxxps://freeipapi[.]com/api/json/`
  * **高危 API 与交互能力**：`osascript`（`display dialog ... with hidden answer`、`set volume with output muted`）、`_OBJC_CLASS_$_NSTask`、钥匙串导出（`dumpKeychainPasswords`）、加密钱包与浏览器数据采集（`collectWalletData`、`/Google/Chrome`、`fileGrabWithCompletion:`）
  * **样本哈希与本地样本总库路径**：
    * DMG 载荷 SHA-256：`667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280`
    * 原始压缩归档 SHA-256：`e09d6ca9e18e84d036eaa43100498e5dcf1017d91fdc14ea4704fbd3f9da0694`
    * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/BusinessLure-DMG_667e278ef52f_667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip`
    * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/BusinessLure-DMG_667e278ef52fa525.dmg`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商务文档鱼叉投递与磁盘映像伪装

* **行为序列与强迫交互**：
  1. 依据原归档收录的 MalwareBazaar 情报记录，攻击者将体积为 `2,834,592` 字节（`2.83 MB`）的 macOS 磁盘映像命名为 `Urgent_report_final.dmg`（“紧急终版报告”），针对企业 Mac 员工开展办公鱼叉投递。
  2. 常规商业报告以 `.pdf`、`.docx` 或 `.xlsx` 格式交付；攻击者利用年底或紧急汇报的时间压力，借文档命名掩盖 `.dmg` 可执行磁盘映像的真实属性，诱使用户将其视为待阅文档或加密文档容器而双击打开。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体邮件或聊天诱骗话术（外层投递载体文案未随单包 DMG 留存；仅样本交付文件名 `Urgent_report_final.dmg` 体现紧迫商务文档诱饵）。

#### 阶段 2：诱导挂载 DMG 与启动伪装 PDF 查看器

* **行为序列与强迫交互**：
  1. 用户双击打开 DMG 后，系统挂载解压体积为 `3.91 MB` 的磁盘卷；镜像内嵌自定义背景图（`has_bg_image=true`），并展示伪装为 PDF 阅读器的应用包 `PDF.viewer.app`（`CFBundleIdentifier=JTI.PDF-viewer`、`CFBundleExecutable=PDF.viewer`、`LSUIElement=false`），诱使用户点击或拖拽运行以“查看报告”。
  2. `PDF.viewer.app` 内部包含 `3` 个 Mach-O 二进制文件，运行后加载 `Foundation`、`AppKit`、`CoreFoundation` 框架，并通过 `-[System executeAppleScript:]`、`-[System runAppleScriptWithPath]` 与 `_OBJC_CLASS_$_NSTask` 派生 `osascript` 执行脚本（涉及 `/tmp/tempAppleScript[.]scpt`），由系统脚本进程承载后续弹窗以脱离第三方应用自身的身份疑点。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 DMG 自定义背景图上的具体引导文案。

#### 阶段 3：静音掩护与仿「System Preferences」假密码框强迫交互

* **行为序列与强迫交互**：
  1. 脚本首先执行 `set volume with output muted` 将系统音量静音，抑制交互期间可能出现的系统提示音以降低用户警觉。
  2. 随后通过 `osascript display dialog` 弹出带有 `with hidden answer`（密码密文掩码）与 `giving up after 30`（30 秒超时自动关闭）的模态对话框，标题冒充 `"System Preferences"` 并搭配黄色警告三角图标（`with icon caution`），谎称启动应用需要更新系统设置并要求输入开机密码。
  3. 用户提交密码后，程序调用 `-[System verifyPassword:password:]` 进行本地验密；在同类 `osascript` 窃密交互序列中，若用户点击 `Cancel`、留空或输入错误口令，弹窗会拦截取消动作并循环重弹报错提示（如 `Incorrect password. Please try again.`），直至迫使用户交出真实管理员密码。
* **真实诱骗原话 / 界面文案**：

> **【样本静态提取假系统偏好设置密码弹窗文案】**
> * 弹窗标题：`"System Preferences"`（直译：「系统偏好设置」）
> * 弹窗正文：`"To launch the application, you need to update the system settings \n\nPlease enter your password[.]"`（直译：「要启动该应用程序，您需要更新系统设置。请输入您的密码。」）

![阶段 3 实景（同序列参考 · 初态保留 Cancel 与 OK 伪双按钮的高仿系统授权弹窗）：macOS 系统授权弹窗在锁图标旁显示进程请求更改并提示输入密码允许操作，用户名已预填为 user、密码框留空，底部同时保留 Cancel 与 OK 按钮以仿冒原生 SecurityAgent 对话框](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列参考 · 本地验密失败后的 System Preferences 风格重输提示框）：灰色标题栏显示 System Preferences，橙色挂锁图标旁提示“Incorrect password. Please try again. (4/10)”，下方为蓝色边框密码输入框与蓝色 Continue 按钮，迫使用户提交真实开机密码](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：钥匙串、浏览器、加密钱包窃密与数据外传

* **行为序列与强迫交互**：
  1. 获取并保存用户口令（`-[System getMacOSPassword]` 配合 `_SYSTEM_PASS` 常量）后，程序调用 `-[System dumpKeychainPasswords]` 导出系统钥匙串凭据，并通过 `-[System collectSystemInfoWithCompletion:]` 与 `-[System getIP:]` 采集主机指纹及公网出口 IP（静态字符串命中 `hxxps://api[.]ipify[.]org/?format=json` 与 `hxxps://freeipapi[.]com/api/json/`）。
  2. 载荷调用 `collectWalletData` 与 `-[System fileGrabWithCompletion:]` 检索 `/Google/Chrome` 浏览器路径、加密钱包数据及目标用户文件，并将抓取文件归集至脚本创建的 `tempFolder-32555443/FileGrabber` 目录。
  3. 收集的数据经 `-[System initWithEncryptionKey:]` / `_encryptionKey` 加密落盘并向外部回传（静态字符串命中上传接口 `hxxps://195[.]24[.]236[.]129/upload`，部分 Mach-O 片段因编译期字符串加密未暴露完整回传协议细节），最后执行 `set volume without output muted` 恢复系统音量。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **DMG 封装与 `Info.plist` 身份伪装实证**：
  * 磁盘映像具备自定义背景图（`has_bg_image=true`），外层体积 `2,834,592` 字节、解压后 `3.91 MB`；内嵌应用包 `PDF.viewer.app`（含 `3` 个 Mach-O，未提取到代码签名证书）。
  * `Info.plist` 元数据：`CFBundleIdentifier=JTI.PDF-viewer`、`CFBundleName=PDF.viewer`、`CFBundleExecutable=PDF.viewer`、版本 `1.0`、`LSMinimumSystemVersion=15.7`、`LSUIElement=false`。
* **内嵌 `osascript` 假密码框与静音反侦察脚本文本**：
  ```applescript
  display dialog "To launch the application, you need to update the system settings \n\nPlease enter your password[.]" with title "System Preferences" with icon caution default answer "" giving up after 30 with hidden answer
  ```
  * 伴生静音与恢复音量脚本片段：`set volume with output muted` / `set volume without output muted`
  * 脚本临时路径与文件抓取目录：`tempAppleScript[.]scpt`（`/tmp/tempAppleScript[.]scpt`）、`baseFolderName=tempFolder-32555443` / `FileGrabber`
* **Mach-O Objective-C 符号表与外部调用导入**：
  * 凭据窃取与本地验密：`-[System getMacOSPassword]`、`-[System verifyPassword:password:]`、`-[System dumpKeychainPasswords]`、`_SYSTEM_PASS`
  * 脚本与子进程派生：`-[System executeAppleScript:]`、`-[System runAppleScriptWithPath]`、`_OBJC_CLASS_$_NSTask`（依赖 `Foundation`、`AppKit`、`CoreFoundation`）
  * 信息采集、钱包窃密与加密外传：`-[System collectSystemInfoWithCompletion:]`、`-[System getIP:]`、`-[System fileGrabWithCompletion:]`、`collectWalletData`、`/Google/Chrome`、`-[System initWithEncryptionKey:]`、`_encryptionKey`
* **静态网络 IOC 与边界说明**：
  * 静态字符串直接命中：`hxxps://195[.]24[.]236[.]129/upload`、`hxxps://api[.]ipify[.]org/?format=json`、`hxxps://freeipapi[.]com/api/json/`（注：二进制内出现的 `hxxp://www[.]apple[.]com/DTDs/PropertyList-1[.]0[.]dtd` 为 plist 标准 DTD 样板声明，非恶意 IOC）。
  * 静态与动态边界：弹窗原文、静音/恢复脚本、抓取目录名、Mach-O Objective-C 符号及三条外联 URL 均由本地静态字节直接证实；而 `Urgent_report_final.dmg` 原始交付名与 `2025-12-08` 首捕时间源于原归档关联的 MalwareBazaar 情报记录，密码输入失败后的动态重弹循环序列结合了同家族 `osascript` 窃密器行为参照。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增独立外部网页报告（本篇基于本地 MalwareBazaar 实样静态逆向归档重整）。
* **真实下载样本**：
  * MalwareBazaar 样本检索：[667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280](https://bazaar.abuse.ch/sample/667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280/)
  * 载荷 SHA-256：`667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280`（原始归档 SHA-256：`e09d6ca9e18e84d036eaa43100498e5dcf1017d91fdc14ea4704fbd3f9da0694`）
  * 本地样本总库归档：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/BusinessLure-DMG_667e278ef52f_667e278ef52fa525c91096133ba86d7236821703d288a4c943d4bbe508079280.zip`
  * 本地样本总库载荷：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/BusinessLure-DMG_667e278ef52fa525.dmg`
