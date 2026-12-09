# [sample] OSX_Genieo_SignedAuthKeychain_67279cc2（有效开发者签名诱导管理员提权并读取钥匙串与劫持浏览器）

* **攻击类型**：高危权限诱导 · 合法开发者签名滥用、伪装媒体组件更新向导诱导管理员提权、钥匙串凭据窃取与浏览器扩展劫持
* **活跃时间与地区**：历史在野样本（Objective-See 样本库收录）· 面向全球 macOS 用户 · 具体发案数、感染量与涉案金额未披露
* **涉事软件与样本**：
  * **伪装载体**：视频解码器 / 媒体播放器更新（如 `Video Decoder` / `Flash Player Update`）或浏览器组件更新安装包（`.pkg` / `.dmg`）
  * **恶意家族**：`OSX.Genieo`（`InstallMac`）
  * **开发者签名与标识**：有效苹果开发者签名 `Developer ID Application: Amir Kanter (N7S5HMZ5Z9)`，标识符 `com.amirk.AppAK`
  * **目标应用与相关域名**：Safari、Chrome 浏览器；明文串包含 `mail[.]google[.]com/mail/` 与 `hxxp://deelay[.]me`
  * **高危权限与系统接口**：管理员 root 权限（`AuthorizationExecuteWithPrivileges`）、macOS 钥匙串读写（`SSKeychain` / `SecItemCopyMatching`）、登录项开机自启（`LSSharedFileList` / `LaunchAgents`）与辅助功能/脚本控制（`NSAppleScript`）
  * **核心载荷哈希**：`67279cc27e12309766cf045c2e499a92fe31017acec7586912275f3933cad366`（归档内路径 `Genieo (InstallMac)/Genieo`，1,175,440 字节，`x86_64` Mach-O）
  * **归档包哈希**：`1e9cae56f295c79cc4f6e10960337d02b6c582e1309aa5f8eb1ad500cf124741`（`Genieo (InstallMac).zip`，988,313 字节，含 `3` 项）
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Genieo_67279cc27e12_Genieo (InstallMac).zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Genieo_67279cc27e123097.bin`（解包实样：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\67279cc27e123097\inner_extracted\67279cc2_Genieo`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（伪造解码器或浏览器组件更新告警）

* **行为序列与强迫交互**：
  1. 攻击者通过网页弹窗、广告劫持或下载站，谎称用户的视频播放器过期、缺少视频解码器或浏览器缺少必需组件/字体，诱导下载并打开 `OSX.Genieo` 安装包（`.dmg` / `.pkg`）。
  2. 安装包携带有效的 Apple Developer ID 签名（`Amir Kanter (N7S5HMZ5Z9)`，`com.amirk.AppAK`），借合法签名直接通过早期 macOS Gatekeeper 的首次门禁校验，降低用户警惕。
* **真实诱骗原话 / 界面文案**：

> **【同家族伪更新向导参考话术】**
> * `"Your video player is out of date. Install the update to keep watching."`（您的视频播放器已过期。请安装更新以继续观看。）

![阶段 1 实景（序列实拍参照）：网页端伪造浏览器缺少系统字体/必要组件的更新拦截弹窗参照（在乱码页面背景上弹出「System font required」白色对话框，提示缺少系统组件并提供「Skip」与高亮「Download font」按钮诱导下载安装包）](../../../../assets/samples/macos/ref_lab_chrome_font_required_lure.png)

#### 阶段 2：伪安装向导逐屏诱导

* **行为序列与强迫交互**：
  1. 用户双击运行后，样本内部由 `InstallerManager` 驱动 AppKit 原生窗口 `InstallerWindow` 与 `PopupDialog` 呈现完整的正规软件更新安装向导。
  2. 界面提供类似正规安装器的「Install / Continue / Agree and Install」按钮，引导用户逐屏点击「下一步」，为最后的管理员提权弹窗做铺垫。
* **真实诱骗原话 / 界面文案**：

> **【同家族向导按钮与提示（参考）】**
> * 按钮文案：`"Install"` / `"Continue"` / `"Agree and Install"`（安装 / 继续 / 同意并安装）
> * **【原文转述话术】**：向导末尾通过 `PopupDialog` 提示「安装需要管理员权限」。

#### 阶段 3：系统原生授权弹窗诱骗提权与权限扩权

* **行为序列与强迫交互**：
  1. 在安装向导末尾，样本并不自绘假密码框，而是直接调用 macOS `Authorization Services`（`_AuthorizationCreate` 与 `_AuthorizationExecuteWithPrivileges`）触发**真实的系统管理员授权对话框**。
  2. 用户误以为输入密码是完成“视频解码器/系统组件安装”的必经步骤，输入真实管理员口令后，恶意程序即获取 root 级执行能力。
  3. 在同类权限扩展序列中，恶意组件还会高仿 `com.apple.*` 系统服务命名请求系统设置变更，或在「Security & Privacy → Accessibility」诱导/授予电脑控制权。
* **真实诱骗原话 / 界面文案**：

> **【系统原生管理员授权弹窗（同家族触发文案）】**
> * `"Installer wants to make changes. Enter your password to allow this."`（Installer 想要进行更改。输入密码以允许此操作。）

![阶段 3 实景（序列实拍参照）：macOS 系统授权弹窗参照（锁图标旁显示仿冒系统服务名 `com.apple.audio.driver2 wants to make changes.`，要求输入密码允许操作）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（序列实拍参照）：macOS「Security & Privacy → Privacy → Accessibility」辅助功能权限面板参照（右侧列表勾选允许应用控制电脑）](../../../../assets/samples/macos/ref_lab_objsee_coldroot_tcc_accessibility.png)

#### 阶段 4：持久化驻留、钥匙串窃密与浏览器劫持

* **行为序列与强迫交互**：
  1. **系统持久化与防清理**：调用 `_LSSharedFileListCreate`、`_kLSSharedFileListSessionLoginItems` 与 `_LSSharedFileListItemResolve` 注册登录项，并包含 `_LSSharedFileListItemRemove` 能力；同时在 `%@/LaunchAgents` / `Library/LaunchAgents` 写入持久化配置以维持开机自启。
  2. **钥匙串凭据枚举与读取**：调用 `SSKeychain` 类方法（`accountsForService:`、`allAccounts:`、`passwordForService:account:`、`passwordDataForService:account:error:`、`installExtensionInKeychain:`、`mergeIntoKeychain:`）及底层 `_SecItemCopyMatching` / `_SecItemAdd` 读取系统及浏览器保存的口令与凭据；同时利用 `OSInfo`（`getSystemUUID`）采集设备指纹。
  3. **浏览器扩展静默安装与流量劫持**：借助 `NSAppleScript`、`SafariBrowserUtils`、`SafariSetSpParams`、`ChromeExtStatus` 及 `libsqlite3` 读写浏览器本地数据库、篡改 Safari/Chrome 设置并静默安装扩展（含 `.safariextz` / `.safariextension` 及 `'Safari extension was installed by us.'` 状态串），进而劫持默认搜索与 `mail[.]google[.]com/mail/` 等站点流量（明文串含 `hxxp://deelay[.]me`）。

*(注：本样本的 `Developer ID` 签名、AppKit 伪向导类、Authorization Services 提权符号、`SSKeychain`/`SecItem` 接口、登录项/LaunchAgents 路径与 Safari/Chrome 扩展劫持符号均由本地 Mach-O 静态字节直接证实；向导首屏逐字推销文案与 `AuthorizationExecuteWithPrivileges` 动态弹窗触发时序系结合 `OSX.Genieo` 同家族既有行为特征还原。)*

---

### 真实样本静态逆向与代码对抗特征

* **有效开发者签名与 Mach-O 静态画像**：
  * 本地实测 `Genieo (InstallMac)/Genieo` 为 `1,175,440` 字节未加壳 `x86_64` Mach-O 二进制。
  * 代码签名链完整且有效：`Developer ID Application: Amir Kanter (N7S5HMZ5Z9)`，标识符 `com.amirk.AppAK`，用于绕过早期 Gatekeeper 对未签名应用的拦截。
* **伪安装向导与提权 API 符号**：
  * Objective-C 类表实测包含 `InstallerWindow`、`InstallerManager`、`PopupDialog`（依托 AppKit 构造多层安装向导）。
  * 导入符号直接命中 `_AuthorizationCreate` 与 `_AuthorizationExecuteWithPrivileges`，用于拉起系统级管理员授权并执行特权操作。
* **钥匙串读取、持久化与浏览器劫持符号/明文串**：
  * 钥匙串相关：`SSKeychain` 类及 `+[SSKeychain accountsForService:]`、`+[SSKeychain allAccounts:]`、`+[SSKeychain passwordForService:account:]`、`passwordDataForService:account:error:`、`installExtensionInKeychain:`、`mergeIntoKeychain:`，以及 Security 框架导入 `_SecItemCopyMatching`、`_SecItemAdd`。
  * 持久化与设备指纹：`_LSSharedFileListCreate`、`_kLSSharedFileListSessionLoginItems`、`_LSSharedFileListCopySnapshot`、`_LSSharedFileListItemResolve`、`_LSSharedFileListItemRemove`，以及 `%@/LaunchAgents`、`Library/LaunchAgents`、`ServiceManagement`、`OSInfo`（`getSystemUUID`）。
  * 浏览器控制与目标特征：`SafariBrowserUtils`、`SafariSetSpParams`、`ChromeExtStatus`、`NSAppleScript`、链接 `WebKit`/`Carbon`/`libsqlite3`；明文字符串包含 `'Safari extension was installed by us.'`、`.safariextz`、`.safariextension`、`hxxp://deelay[.]me` 及 `hxxps://mail[.]google[.]com/mail/`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立新增外部网页报告（本篇基于本地 Objective-See 样本库实样静态逆向与既有家族行为档案重构）。
* **真实下载样本**：
  * 核心载荷 SHA-256：`67279cc27e12309766cf045c2e499a92fe31017acec7586912275f3933cad366`（`Genieo (InstallMac)/Genieo`）
  * 归档包 SHA-256：`1e9cae56f295c79cc4f6e10960337d02b6c582e1309aa5f8eb1ad500cf124741`（`Genieo (InstallMac).zip`）
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/OSX.Genieo_67279cc27e12_Genieo (InstallMac).zip`；`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/OSX.Genieo_67279cc27e123097.bin`
  * 本地解包实样路径：`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\67279cc27e123097\inner_extracted\67279cc2_Genieo`
* [Genieo macOS Browser Hijacker and Keychain Prompt Automation Technical Breakdown](https://www.iru.com/threats/genieo)
