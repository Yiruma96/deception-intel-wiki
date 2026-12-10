# [事件] macOS恶意应用借AXUIElement自动化填密多米诺自授权与绕过安全Picker逼开永久全盘录屏权限

* **攻击类型**：macOS 高危权限诱导 · TCC 系统级永久隐私权限诱导集群（包含 `AXUIElement` 自动化填密与辅助功能多米诺自授权、借本地清理功能绕过文件 Picker 索要永久全盘访问、冷启动零业务假报错轮询锁死门控、以及商业间谍软件诱导开启辅助功能实施静音截屏与击键监听）
* **活跃时间与地区**：涵盖历史商业监控与 Objective-See macOS Malware Collection 收录样本（`M2A-01` `AoboKeylogger`、`M2B-01` `InspectorCleaner`、`M3-01` `PasivRobber`）及 2026 年 MalwareBazaar 捕获样本（`M4-01` `fda_worker`） · 面向全球中英文及通用桌面端用户（其中 `AoboKeylogger` 内置完整 `en.lproj` 与 `zh_CN.lproj` 中英双语界面资源；原始样本档案未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **实样 1 · `fda_worker`（辅助功能多米诺自授权样本 `M4-01`）**：
    * **文件名 / 伪装命名空间**：`fda_worker.sample`（C++ 命名空间伪装为 `cloudsync_impl` 云同步组件，含 `permission_helper` 模块）
    * **二进制规格**：`6,348,160` 字节 Universal Fat Mach-O（`arm64` + `x86_64`，`34` 条 load command）
    * **链接框架与关键符号**：链接 `ApplicationServices`、`CoreGraphics`、`Security`、`AppKit`、`IOKit`、`libsqlite3.dylib` 等；暴露符号 `_AXIsProcessTrustedWithOptions`、`_AXUIElementCreateSystemWide`、`_AXUIElementCreateApplication`、`_AXUIElementCopyAttributeValue`、`_AXUIElementGetPid`、`cloudsync_impl::permission_helper::run_accessibility_grant`、`run_tcc_flip_grant`、`run_tcc_flip_batch`、`unlock_system_preferences_authdb`、`sync::keychain_v2::dump`、`safari/firefox/chromium::grab_raw_files`、`chromium::grab_wallet_extensions`（及分析档案记录的 `waitForPasswordField`、`handleAuthOnly`、`KeychainParser::decrypt_db_blob`、`decrypt_symmetric_keys`）
    * **SHA-256**：`e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/fda_worker_e8b7503f40fb_e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/fda_worker_e8b7503f40fbcc41.macho`
  * **实样 2 · `InspectorCleaner`（绕过文件 Picker 索要永久全盘访问样本 `M2B-01`）**：
    * **应用名 / Bundle ID**：`InspectorCleaner.app` / `com.InspectorCleaner.InspectorCleaner`（版本 `9.5 (51)`，`LSMinimumSystemVersion=10.10`）
    * **签名证书**：`Developer ID Application: Iryna Vorokh (KMPD66L3ST)`（正式开发者签名，entitlements 为空）
    * **二进制规格与框架**：ZIP 归档 `4,596,954` 字节，主可执行体 `InspectorCleaner` 为 `215,760` 字节 64 位 `x86_64` Swift/AppKit Mach-O（内嵌 `LetsMove.framework`、`libswiftAppKit.dylib`、`libswiftCore.dylib`；原分析档案另记录 `Main.storyboardc` 与 `org.cocoapods.STPrivilegedTask` v1.0.1）
    * **关键 API 与字符串**：`_OBJC_CLASS_$_NSAlert`（`setAlertStyle:`、`runModal`）、`_OBJC_CLASS_$_NSTask`（`setStandardError:`）、`removeItemAtURL:error:`、`moveItemAtPath:toPath:error:`、`Security.framework`、`/bin/sh`、`full disk access`
    * **SHA-256**：`f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/InspectorCleaner_f2d2f7d13330_f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/InspectorCleaner_f2d2f7d133309fe0.zip`
  * **实样 3 · `PasivRobber`（冷启动假报错门控样本 `M3-01`）**：
    * **成员构成**：`PasivRobber.zip`（`80,812,144` 字节）内含无签名 `x86_64` Mach-O `PasivRobber/wsus`（`8,136,408` 字节，无签名、无 entitlements）、安装器包 `PasivRobber/zmn2.0.6839.pkg`（`78,418,345` 字节）及 `readme.txt`（含引用链接 `https://www.kandji.io/blog/pasivrobber`）
    * **链接框架与关键符号**：链接 `AVFoundation`、`CoreMedia`、`CoreVideo`、`CoreGraphics`；Mach-O 符号含 `ScreenCapture::ScreenCaptureLite::CaptureScreen`、`GetRects`/`GetDifs`、`CSystemServiceImpl`、`CMsgCenterClient::CheckSystemVersionUpper`、`sqlite3_exec_callback`（分析档案另记录探测 `kTCCServiceSystemPolicyAllFiles` 与 `kTCCServiceScreenCapture`、`CGDisplayCreateImage` 及持久化 `LaunchDaemons/com.myam.plist`）
    * **SHA-256（内层 `wsus`）**：`0fd32b8f304531e121e19a50f64586a446bf74818caa645bad8d6b71673a350a`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PasivRobber_0fd32b8f3045_PasivRobber.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PasivRobber_0fd32b8f304531e1.bin`
  * **实样 4 · `AoboKeylogger` / `Baoba`（商业间谍与静音截屏样本 `M2A-01`）**：
    * **应用束与二进制**：`AbkPro.app`（ZIP 解包共 `193` 个成员；核心二进制 `AbkPro` 为 `389,852` 字节 `cafebabe` 无签名 `i386` Mach-O，独立 SHA-256 `2b50146c20621741642d039f1e3218ff68e5dbfde8bb9edaa0a560ca890f0970`）
    * **内嵌框架与外联端点**：`Connection.framework`、`EDCommon`、`EDMessage`、`ShortcutRecorder`、`DropletLauncher`；完整 `en.lproj` / `zh_CN.lproj` 资源（`Passphrase.nib`、`KTLog.nib`、`ConnectionOpenPanel.nib`、`DropletLauncher.nib`、`Localizable.strings`）；端点 `hxxp://aobo[.]cc/purchase`、`hxxps://license[.]awosoft[.]com/auth/check/`、`hxxps://www[.]plimus[.]com/jsp/validateKey[.]jsp?action=REGISTER&productId=218832&key=%@-%@-%@-%@`、`hxxp://checkip[.]dyndns[.]org`
    * **高危 API 与命令**：`_AXUIElementCreateApplication`、`_AuthorizationExecuteWithPrivileges`、`screencapture -xC -tjpg %@`、`dscl . -ls /Users home | grep -i /User | awk '{print $1}' > %@`、`sqlite3_bind_*`/`sqlite3_column_*`、`LSUIElement`
    * **SHA-256（归档 ZIP）**：`7ee8801e033b886ba13e82719c9571d8aa033c12c9faabac5c26e38eb7cea1a5`
    * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/AoboKeylogger_7ee8801e033b886b.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：温和工具伪装、正式签名或商业外衣落地

* **行为序列与强迫交互**：
  1. **云同步与效率工具伪装（`fda_worker`）**：以 `6.35 MB` 双架构通用二进制单文件落地，C++ 命名空间伪装为正常云同步组件 `cloudsync_impl`，规避一次性索要全盘、录屏与管理员口令引起的警觉。
  2. **正式签名清理工具伪装（`InspectorCleaner`）**：伪装为界面清爽、带版本 `9.5 (51)` 的 iMessage 垃圾与附件清理工具 `InspectorCleaner.app`，利用有效开发者证书 `Developer ID Application: Iryna Vorokh (KMPD66L3ST)` 签发（且包内无脚本落地），从而通过 macOS Gatekeeper 的基础身份校验。
  3. **企业运维 / 无签名安装包落地（`PasivRobber`）**：通过 `PasivRobber.zip` 投递未签名原生客户端 `wsus`（`8.1 MB`）与安装器包 `zmn2.0.6839.pkg`，以系统服务与企业运维组件形态运行，并调用 `CMsgCenterClient::CheckSystemVersionUpper` 探测 macOS 版本以适配系统隐私面板路径。
  4. **中英双语商业监控外衣（`AoboKeylogger / Baoba`）**：以缩写名 `AbkPro.app` 弱化监控特征，内嵌 `en.lproj` 与 `zh_CN.lproj` 双语 `.nib` 界面及 `eSellerate` / `license.awosoft.com` 商业授权校验模块，借“合法商业许可证/日志监控工具”外衣降低戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（商业外衣与双语伪装）】**
> * `AoboKeylogger` 内嵌 `aobo.cc/purchase`、`license.awosoft.com/auth/check/` 与 `plimus.com` 密钥校验接口，并通过 `en.lproj` 与 `zh_CN.lproj` 下的 `Passphrase.nib`、`KTLog.nib`、`DropletLauncher.nib` 将自身包装为正规商业日志与监控软件。

#### 阶段 2：单点诱开辅助功能、绕过文件 Picker 或冷启动假报错门控

* **行为序列与强迫交互**：
  1. **先骗单一辅助功能开关（`fda_worker`）**：冷启动先调用 `AXIsProcessTrusted` / `AXIsProcessTrustedWithOptions` 探测是否具备辅助功能信任状态，未授权时以云同步/效率辅助的温和理由引导用户仅开启 `Accessibility（辅助功能）` 单一开关。
  2. **原生 `NSAlert` 绕过安全 Picker 逼开永久全盘访问（`InspectorCleaner`）**：常规附件清理只需通过系统安全文件 Picker 单次授权目录，但 `InspectorCleaner` 调用原生 `NSAlert`（`setAlertStyle:` + `runModal`），刻意以清理受 TCC 保护的 `~/Library/Messages` iMessage 附件为由，单向引导用户前往「系统设置 → 隐私与安全性 → 完全磁盘访问（Full Disk Access）」永久开启开关。
  3. **冷启动零业务假报错循环锁死（`PasivRobber`）**：`wsus` 启动后不展示任何正常业务功能，直接轮询 `kTCCServiceSystemPolicyAllFiles`（全盘访问）与 `kTCCServiceScreenCapture`（屏幕录制）TCC 授权状态；未获授权前循环弹出故障报错文本，彻底封堵跳过或降级使用入口，直至检测权限生效才转为成功提示。
  4. **管理员提权与引导开启 Universal Access（`AoboKeylogger`）**：先调用旧版提权 API `_AuthorizationExecuteWithPrivileges` 弹出系统原生管理员密码授权框，随后在多处 `.nib` 界面中明确引导用户前往系统偏好设置的通用访问/辅助功能面板（`Universal Access`）勾选授权。
* **真实诱骗原话 / 界面文案**：

> **【`InspectorCleaner` 绕过 Picker 逼开全盘访问逐字文案（分析档案实录）】**
> * `"Delete all received iMessage attachments. In order to be able to do this, InspectorCleaner needs full disk access."`（删除所有已接收的 iMessage 附件。为了能够执行此操作，InspectorCleaner 需要完全磁盘访问权限。）
>
> **【`PasivRobber` 冷启动 TCC 轮询门控报错与放行文案（分析档案实录）】**
> * 未授权循环阻断报错：`"Fail, Add full Disk access fail, please checking..."`（失败，添加完全磁盘访问权限失败，请检查……）
> * 授权通过确认态：`"Success, Add full disk access success !"`（成功，添加完全磁盘访问权限成功！）
>
> **【`AoboKeylogger` 多处 `.nib` 资源明文系统设置路径指引】**
> * `"System Preferences > Universal Access."`（系统偏好设置 > 通用访问。）
> * `"System Preferences>Universal Access"`（系统偏好设置>通用访问）
>
> **【原文转述话术（`AoboKeylogger` 原生提权弹窗）】**
> * 通过 `_AuthorizationExecuteWithPrivileges` 唤起 macOS 原生系统管理员认证框，要求输入管理员口令以完成特权监控组件的安装或权限写入。

#### 阶段 3：`AXUIElement` 自动化填密与多米诺级联自授全盘权限（`fda_worker`）

* **行为序列与强迫交互**：
  1. 在 `fda_worker` 骗得基础辅助功能权限后，即启动 `AXUIElement` 多米诺级联自授权机制，无需用户手动勾选其他敏感开关。
  2. 后台拉起系统「隐私与安全性」面板，调用 `AXUIElementCreateSystemWide`、`AXUIElementCreateApplication`、`AXUIElementCopyAttributeValue`、`AXUIElementCopyActionNames` 及 `AXUIElementGetPid` 实时遍历系统设置控件树；同时通过 `waitForPasswordField(__AXUIElement const*, int)` 轮询等待系统认证密码框出现，并由 `handleAuthOnly(__AXUIElement const*, NSString*)` 自动填入口令或驱动 `CGEvent` 合成点击完成授权确认。
  3. 接着调用 `permission_helper::run_accessibility_grant`、`run_tcc_flip_grant` 与 `run_tcc_flip_batch` 批量翻转 TCC 授权条目实现全盘访问（Full Disk Access）自授权，并通过 `unlock_system_preferences_authdb` 解锁系统设置授权数据库，在用户尝试手动取消授权时自动回填与重勾，实现防撤权闭环。
* **真实诱骗原话 / 界面文案**：`fda_worker` 直接通过 `AXUIElement` 跨进程操纵苹果原生「系统设置」面板控件树并代点开关，本身不依赖自绘弹窗诱导话术。

#### 阶段 4：永久潜伏、全盘档案/钥匙串解密与静音全屏窃录

* **行为序列与强迫交互**：
  1. **无子进程直解钥匙串与浏览器/钱包收割（`fda_worker`）**：全盘访问生效后，不调用外部 `security` 命令行工具，直接在 C++ 进程内经 `libsqlite3.dylib` 与 `KeychainParser::decrypt_db_blob`、`decrypt_symmetric_keys()`、`sync::keychain_v2::dump`（结合 `tmutil` 与 APFS 快照解析）解密 `login.keychain-db` 对称密钥及所有明文密码与密钥块；同时调用 `safari/firefox/chromium::grab_raw_files` 与 `chromium::grab_wallet_extensions` 抓取浏览器原始数据库与加密货币钱包扩展数据。
  2. **文档删除/搬运能力（`InspectorCleaner`）**：获全盘授权后可对全盘用户目录（含 `~/Library/Messages`、邮箱、浏览器及文档目录）执行无限制读写，并具备调用 `NSTask`、`/bin/sh` 及 `removeItemAtURL:error:` / `moveItemAtPath:toPath:error:` 操控文件的能力。
  3. **守护进程持久化与差分全屏截屏（`PasivRobber`）**：借助 `ScreenCaptureLite::CaptureScreen` 与 `GetRects`/`GetDifs` 脏矩形差分实现低开销持续多屏截屏，结合 `sqlite3_exec_callback` 批量读取全盘数据库、`/Desktop/` 与 `/Documents/` 文件，并写入 `LaunchDaemons/com.myam.plist` 持久化驻留。
  4. **后台隐身静音截屏与浏览器历史采集（`AoboKeylogger`）**：配置 `LSUIElement` 隐藏 Dock 图标，利用 `_AXUIElementCreateApplication` 跨应用读取窗口文本与击键；周期执行 `screencapture -xC -tjpg %@`（`-x` 静音、`-C` 含光标）全屏抓拍；遍历读取 Safari（`~/Library/Safari/History.plist`）、Firefox（`~/Library/Application Support/Firefox/Profiles`）与 Chrome（暂存 `/tmp/ChromeHistory.tmp`）历史记录，并执行 `dscl . -ls /Users home | grep -i /User | awk '{print $1}' > %@` 枚举账户后写入本地 SQLite 数据库由 `Connection.framework` 外传。
* **真实诱骗原话 / 界面文案**：原文与样本档案未披露本阶段新增面向用户的交互话术。

---

### 真实样本静态逆向与代码对抗特征

* **`fda_worker`（`e8b7503f`）C++ 自动化自授权与钥匙串解密符号实证**：
  * 6,348,160 字节通用双架构 Mach-O（`arm64` + `x86_64`，`34` 条 load command，链接 `AppKit`、`ApplicationServices`、`CoreGraphics`、`Security`、`IOKit`、`libsqlite3.dylib`）。
  * **核心自动化控制符号**：`_AXIsProcessTrustedWithOptions`、`_AXUIElementCreateSystemWide`、`_AXUIElementCopyAttributeValue`、`_AXUIElementGetPid`、`cloudsync_impl::permission_helper::run_accessibility_grant`、`run_tcc_flip_grant`、`run_tcc_flip_batch`、`unlock_system_preferences_authdb`（及分析档案记录的 `waitForPasswordField(__AXUIElement const*, int)`、`handleAuthOnly(__AXUIElement const*, NSString*)`）。
  * **本地解密与数据收割符号**：`cloudsync_impl::sync::keychain_v2::dump`、`KeychainParser::decrypt_db_blob(std::string const&)`、`decrypt_symmetric_keys()`、`safari/firefox/chromium::grab_raw_files`、`chromium::grab_wallet_extensions`。
* **`InspectorCleaner`（`f2d2f7d1`）正式签名 Swift 二进制特征**：
  * ZIP 归档（`4,596,954` 字节）解包 `74` 个成员，主可执行体 `InspectorCleaner.app/Contents/MacOS/InspectorCleaner`（`215,760` 字节，`x86_64`）携带完整 Swift 运行时与 `LetsMove.framework`。
  * 签名证书为 `Developer ID Application: Iryna Vorokh (KMPD66L3ST)`，entitlements 为空（无沙箱约束）；静态导入 `_OBJC_CLASS_$_NSAlert`（`setAlertStyle:`、`runModal`）、`_OBJC_CLASS_$_NSTask`（`setStandardError:`）、`removeItemAtURL:error:`、`moveItemAtPath:toPath:error:`，字符串含 `full disk access`、`Security.framework` 与 `/bin/sh`（原分析档案另记录 `Main.storyboardc`、`STPrivilegedTask.framework` 与 Swift 原子 XOR 例程 `fetchAndXor`）。
* **`PasivRobber`（`0fd32b8f`）原生截屏与持久化特征**：
  * `PasivRobber/wsus` 为 `8,136,408` 字节无签名 `x86_64` Mach-O（`45,694` 个符号，链接 `AVFoundation`、`CoreMedia`、`CoreVideo`、`CoreGraphics`），暴露符号 `__ZN13ScreenCapture17ScreenCaptureLite13CaptureScreenERNSt3__16vectorINS_17MonitorScreenInfoENS1_9allocatorIS3_EEEEbiii`、`GetRects`/`GetDifs`、`__ZN14CSystemService18CSystemServiceImplC1Ev`、`__ZN16CMsgCenterClient23CheckSystemVersionUpperEiiRKNSt3__112basic_string...` 与 `__Z21sqlite3_exec_callbackPviPPcS1_`。
  * 同包内嵌未解包安装器 `zmn2.0.6839.pkg`（`78,418,345` 字节）及 `readme.txt`（指向 `https://www.kandji.io/blog/pasivrobber`）。
* **`AoboKeylogger / Baoba`（`7ee8801e`）双语监控与明文命令特征**：
  * 无签名 `i386` 通用 Mach-O `AbkPro`（`389,852` 字节）导入 `_AXUIElementCreateApplication` 与 `_AuthorizationExecuteWithPrivileges`；`__cstring` 段直接命中明文命令 `screencapture -xC -tjpg %@`、`dscl . -ls /Users home | grep -i /User | awk '{print $1}' > %@`、Safari/Firefox/Chrome 路径与格式化模板 `<b>Site visited on:%@ at:%@ in Safari:</b>…`，以及双语 `.nib` 中反复出现的 `"System Preferences > Universal Access."` 路径指引。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本案基于 Objective-See macOS Malware Collection（`M2A-01`、`M2B-01`、`M3-01`）与 MalwareBazaar 2026 捕获实样（`M4-01`）的本地实测逆向整理；其中 `PasivRobber` 归档内 `readme.txt` 附带分析文章链接 [PasivRobber - Kandji Blog](https://www.kandji.io/blog/pasivrobber)。
* **真实下载样本**：
  * **样本 1（`fda_worker` `M4-01`）**：完整 SHA-256 `e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/fda_worker_e8b7503f40fb_e8b7503f40fbcc41ed6769584b410da29827e505160290335454214074b7a511.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/fda_worker_e8b7503f40fbcc41.macho`
  * **样本 2（`InspectorCleaner` `M2B-01`）**：完整 SHA-256 `f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/InspectorCleaner_f2d2f7d13330_f2d2f7d133309fe0afacbfac26475ac269c7413a97bf695c1360e0b468faf8d6.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/InspectorCleaner_f2d2f7d133309fe0.zip`
  * **样本 3（`PasivRobber` `M3-01`）**：完整 SHA-256 `0fd32b8f304531e121e19a50f64586a446bf74818caa645bad8d6b71673a350a` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/raw_archives/PasivRobber_0fd32b8f3045_PasivRobber.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/PasivRobber_0fd32b8f304531e1.bin`
  * **样本 4（`AoboKeylogger / Baoba` `M2A-01`）**：完整 SHA-256 `7ee8801e033b886ba13e82719c9571d8aa033c12c9faabac5c26e38eb7cea1a5` · 本地总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/AoboKeylogger_7ee8801e033b886b.zip`
