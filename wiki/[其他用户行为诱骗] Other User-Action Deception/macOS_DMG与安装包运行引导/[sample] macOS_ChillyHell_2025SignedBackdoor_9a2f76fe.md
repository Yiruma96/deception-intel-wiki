# [sample] macOS ChillyHell 有效签名模块化后门与 launchd 服务接管样本分析（9a2f76fe）

* **攻击类型**：高危权限诱导 / 持久驻留后门 · macOS 有效开发者签名滥用、本地账户枚举与 `launchd` 服务接管防撤权（`ChillyHell` 家族）
* **活跃时间与地区**：2025 年由 Jamf Threat Labs 披露；具体受影响国家地区与在野感染规模未在原始档案中披露（来源池：`ObjectiveSee_Local`）
* **涉事软件与样本**：
  * **恶意家族与归档名**：`ChillyHell`，原始归档名 `ChillyHell.zip`，样本内路径 `ChillyHell/applet.app/Contents/MacOS/applet`
  * **开发者签名与 Bundle ID**：持有有效 Apple 第三方开发者签名 `Developer ID Application: Maxim Sudakov (R868N47FV5)`（由 `Apple Developer ID Certification Authority` 签发），`signing_id=com.example.www`（通用默认占位标识符），`LSUIElement=false`（非隐身后台包）、无 Entitlements
  * **载体形态与体积**：`Mach-O x86_64`（`361,680` 字节，magic `cffaedfe07000001`），通用 AppleScript applet 外壳
  * **静态高敏字符串与外联地址**：`dscl -plist . -readall /Users RecordName UniqueID UserShell NFSHomeDirectory`、`launchctl start` / `launchctl load -F` / `launchctl unload -F` / `launchctl asuser %d`、`Library/LaunchDaemons/`、`Library/LaunchAgents/`、`hxxps://google[.]com/`
  * **主载荷 SHA-256**：`9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953`
  * **归档包 SHA-256**：`0c529d7549cb0f758cab5fd8849e8b4d22a4cd13e09ba53cea4b927b7203eee9`
  * **样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ChillyHell_9a2f76fecb29_ChillyHell.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ChillyHell_9a2f76fecb290b94.bin`
  * **本地解包实样路径**：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\9a2f76fecb290b94\applet`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：有效签名通用 Applet 外壳投递与启动

* **行为序列与强迫交互**：
  1. 样本以通用 AppleScript `applet.app`（内层可执行体 `applet`，`361,680` 字节）形态交付，虽保留了高度模板化的占位标识符 `com.example.www` 且不设后台隐身标记（`LSUIElement=false`），但持有有效的苹果开发者签名 `Developer ID Application: Maxim Sudakov (R868N47FV5)`。
  2. 受害者双击启动该 `.app` 时，合法的 Developer ID 签名链可使 Gatekeeper 将其识别为已验签开发者应用而直接放行，无需诱导用户右键绕过。
* **真实诱骗原话 / 界面文案**：本样本静态字节未提取到外部投递页或安装包引导文案（AppleScript 脚本正文 `main.scpt` 未出现在静态明文提取结果中）。

![阶段 1 实景（同行为序列诱导场景参照）：面向开发者的终端命令行安装与授权引导页，展示恶意工具常借研发/系统组件名义诱导用户启动并确认授权的入口形态](../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：系统风格弹窗与管理员服务安装诱导

* **行为序列与强迫交互**：
  1. 样本在 `CoreFoundation` 导入符号中实测包含 `_CFUserNotificationDisplayAlert`，具备弹出 macOS 原生系统风格警告/通知对话框的字节级能力。
  2. 在向 `Library/LaunchDaemons/` 安装系统级 root 常驻服务阶段，按此类系统服务安装逻辑会触发 macOS 原生管理员授权弹窗诱导用户输入口令允许更改（或以警告弹窗诱导点击确认）；样本内未发现基于 `NSAlert+libpam` 或自绘 WebView 的假密码框证据。
* **真实诱骗原话 / 界面文案**：本样本静态字节未提取到 `_CFUserNotificationDisplayAlert` 调用时传入的逐字弹窗文案。

![阶段 2 实景（同行为序列系统授权弹窗参照）：macOS 系统变更授权弹窗（提示组件请求进行更改，要求输入当前用户密码并点击 OK 按钮），对应安装系统级 LaunchDaemons 时的典型权限确认界面](../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

#### 阶段 3：本机账户与服务管理环境枚举

* **行为序列与强迫交互**：
  1. 样本内部存在 C++ 服务探测类符号 `StartupInstall::DetectServiceManagingSystem` 与 `StartupInstall::IsKnownServiceManager`，用于识别目标主机的进程与服务管理环境。
  2. 同时通过调用命令 `dscl -plist . -readall /Users RecordName UniqueID UserShell NFSHomeDirectory` 枚举本机全部用户账户名、UID、登录 Shell 及主目录路径，为后续提权、多账户部署或凭据收集提供目标清单；此外静态串中包含 `hxxps://google[.]com/`，疑似用于网络连通性探测。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

#### 阶段 4：`launchd` 强制加载/卸载服务接管与持久驻留（防撤权边界说明）

* **行为序列与强迫交互**：
  1. 样本导入 `_system` 与 `_popen` 执行底层命令，并在静态明文串中明确包含 `Library/LaunchDaemons/`、`Library/LaunchAgents/` 路径以及 `launchctl start`、`launchctl load -F`、`launchctl unload -F`、`launchctl asuser %d` 指令，用于在用户态与系统 root 级强制接管、加载并重启持久化服务。
  2. 根据 Jamf 外部披露，该样本被归类为模块化 macOS 后门；需要如实界定的是：本样本在本地字节层面呈现的持久化与“防撤权”控制载体为 `launchd` 服务强制加载/卸载（`launchctl load -F / unload -F`），静态字符串中未发现 TCC 或辅助功能（Accessibility）权限操控字符串，且实际远控 C2 服务器地址未在静态明文中暴露。
* **真实诱骗原话 / 界面文案**：原文及本样本静态字节未披露本阶段具体话术。

![阶段 4 实景（同行为序列防撤权控制界面参照）：macOS「Security & Privacy → Accessibility（辅助功能）」权限面板参照；注：ChillyHell 实样静态字节层面的服务接管依赖 launchd/launchctl，而非辅助功能 TCC 列表](../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

---

### 真实样本静态逆向与代码对抗特征

* **Mach-O 基础属性与有效签名**：
  * 文件路径 `ChillyHell/applet.app/Contents/MacOS/applet`，实测体积 `361,680` 字节，magic `cffaedfe07000001`（`x86_64` Mach-O）。
  * `signing_id="com.example.www"`，证书链为 `Apple Developer ID Certification Authority` 签发的 `Developer ID Application: Maxim Sudakov (R868N47FV5)`；`LSUIElement=false`，无 Entitlements。
* **关键导入 API 与 C++ 符号**：
  * 系统弹窗与命令执行接口：`_CFUserNotificationDisplayAlert`、`_system`、`_popen`。
  * 服务管理探测 C++ 修饰符号：
    ```text
    __ZN14StartupInstall21IsKnownServiceManagerERKNSt3__112basic_stringIcNS0_11char_traitsIcEENS0_9allocatorIcEEEERNS_21ServiceManagingSystemE
    __ZN14StartupInstall27DetectServiceManagingSystemERKNSt3__16vectorI7ProcessNS0_9allocatorIS2_EEEE
    ```
* **实测高敏命令与路径字符串**：
  * 本地账户全量枚举命令：
    ```bash
    dscl -plist . -readall /Users RecordName UniqueID UserShell NFSHomeDirectory
    ```
  * 持久化目录与 `launchctl` 控制命令：`Library/LaunchDaemons/`、`Library/LaunchAgents/`、`launchctl start`、`launchctl load -F`、`launchctl unload -F`、`launchctl asuser %d`。
  * 连通性探测与证书校验 URL：`hxxps://google[.]com/` 及 Apple CRL/OCSP 校验地址（未见真实 C2 域名或模块化指令明文）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无独立外部网页报告链接（本篇为本地落盘恶意样本静态逆向分析档案，并结合 2025 年 Jamf Threat Labs 家族披露背景；原始情报来源池为 `ObjectiveSee_Local`，原关联主事件档案：`[[事件] OSX.FairyTale伪装签名拼写检查器通过Gatekeeper后调用AppleScript提权并异或解码xattr剥离隔离标记案]`）。
* **真实下载样本**：
  * **主载荷 SHA-256**：`9a2f76fecb290b94b214e8a61d0008690f56e2326901ed7fa67b2f8f035d8953`
  * **原始归档包 SHA-256**：`0c529d7549cb0f758cab5fd8849e8b4d22a4cd13e09ba53cea4b927b7203eee9`
  * **样本总库路径**：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/ChillyHell_9a2f76fecb29_ChillyHell.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/ChillyHell_9a2f76fecb290b94.bin`
  * **本地归档与解包路径**：
    * 解包主载荷：[applet](file:///c:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/9a2f76fecb290b94/applet)
    * 加密归档包（Objective-See，密码 `infect3d`）：[ChillyHell.zip](file:///c:/my_huawei/端安全检测智能体/无障碍权限诱导攻击/datasets/mac/malware/objective_see/ChillyHell.zip)
