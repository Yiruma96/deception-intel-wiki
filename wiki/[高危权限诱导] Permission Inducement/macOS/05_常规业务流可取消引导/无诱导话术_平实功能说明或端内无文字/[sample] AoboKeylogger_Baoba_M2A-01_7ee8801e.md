# [sample] AoboKeylogger（Baoba）中英双语界面诱导开启辅助功能与静音截屏监控实测逆向（AbkPro.app / 7ee8801e）

* **攻击类型**：macOS 高危权限诱导（商业间谍软件/键盘记录器、管理员密码提权、`Universal Access` / 辅助功能与全局输入监听诱导及 `screencapture -xC` 静音截屏）
* **活跃时间与地区**：Objective-See macOS Malware Collection 归档样本 `M2A-01`（无签名 `cafebabe` 通用 Mach-O 历史商业监控构建，内置完整 `en.lproj` 英文与 `zh_CN.lproj` 简体中文双语界面资源，面向中英文用户分发）；本机静态元数据、Mach-O 符号表与 `__cstring` 取证核验于 2026-12-06 至 2026-12-07；原始档案未披露具体感染规模与涉案金额
* **涉事软件与样本**：
  * 恶意家族：`AoboKeylogger` / `Baoba`（商业 Stalkerware / Keylogger）
  * 核心应用束与可执行体：`AbkPro.app`（ZIP 归档约 4.69 MB，解包共 193 个成员；核心可执行体 `AbkPro` 为 389,852 字节 `cafebabe` 通用 Mach-O，独立 SHA-256 `2b50146c20621741642d039f1e3218ff68e5dbfde8bb9edaa0a560ca890f0970`，`signed: false`，无代码签名）
  * 内嵌框架与双语资源：`Connection.framework`、`EDCommon`、`EDMessage`（eSellerate 付费授权框架）、`ShortcutRecorder`、`DropletLauncher`；完整 `en.lproj` 与 `zh_CN.lproj` 双语 `.nib` 及 `Localizable.strings`（约 16 KB，含 `Passphrase.nib`、`KTLog.nib`、`ConnectionOpenPanel.nib`、`DropletLauncher.nib`）
  * 内嵌外联端点：`hxxp://aobo[.]cc/purchase`、`hxxps://license[.]awosoft[.]com/auth/check/`、`hxxps://www[.]plimus[.]com/jsp/validateKey[.]jsp?action=REGISTER&productId=218832&key=%@-%@-%@-%@`、`hxxp://checkip[.]dyndns[.]org`
  * 高危 API 与命令符号：`_AXUIElementCreateApplication`、`_AuthorizationExecuteWithPrivileges`、`screencapture -xC -tjpg %@`、`dscl . -ls /Users home | grep -i /User | awk '{print $1}' > %@`、`sqlite3_bind_*` / `sqlite3_column_*`、`LSUIElement`
  * SHA-256 哈希（归档 ZIP）：`7ee8801e033b886ba13e82719c9571d8aa033c12c9faabac5c26e38eb7cea1a5`
  * 样本总库归档：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/AoboKeylogger_7ee8801e033b886b.zip`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：商业监控软件伪装与无签名应用落地

* **行为序列与强迫交互**：
  1. 攻击者或购买者从商业网站或捆绑分发渠道获取 `AbkPro.app`（`AoboKeylogger` 商业键盘记录器），应用名取无害缩写 `AbkPro` 以弱化监控软件直觉特征。
  2. 样本采用无代码签名（`signed: false`）的旧式 `i386` 通用 Mach-O 构建，内置完整 `en.lproj` 英文与 `zh_CN.lproj` 简体中文界面，并集成 `EDCommon` / `EDMessage`（eSellerate 付费授权框架）及 `aobo.cc/purchase`、`license.awosoft.com` 等商业注册端点，借“合法商业许可证/家长或员工监控”外衣降低受害者戒心。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 样本内嵌 `aobo.cc/purchase`、`license.awosoft.com/auth/check/` 与 `plimus.com` 密钥校验接口，并以中英双语 `.nib` 界面（含 `Passphrase.nib`、`KTLog.nib`、`DropletLauncher.nib`）包装为正规商业监控/日志工具；具体长句双语提示语存在于未静态展开的本地化资源中。

#### 阶段 2：调用系统管理员密码弹窗提权安装特权组件

* **行为序列与强迫交互**：
  1. `AbkPro` 启动后通过 AppKit/Cocoa 原生窗口与 `NSAlert` 交互，调用 macOS 旧版特权执行接口 `_AuthorizationExecuteWithPrivileges`。
  2. 系统弹出原生管理员密码授权弹窗，要求用户输入本机管理员账号口令以允许对系统进行更改并安装/写入特权监控组件（可用于配置后续后台持久化或权限写入）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 触发 macOS 原生系统管理员认证窗口（由 `_AuthorizationExecuteWithPrivileges` 发起），要求输入管理员密码以完成监控组件的特权安装或更新。

![阶段 2 实景（同行为序列系统界面参照）：macOS 系统管理员密码授权弹窗（"Installer wants to make changes. Enter your password to allow this."）与命令行辅助安装引导界面参照](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 3：诱导前往系统设置开启永久辅助功能 / 输入监听权限

* **行为序列与强迫交互**：
  1. 应用束多处 `.nib` 资源内嵌明确的系统设置路径指引，要求受害者打开系统偏好设置中的辅助功能/通用访问面板（`Universal Access`，对应现代 macOS 的「隐私与安全性 → 辅助功能 / 输入监听 Input Monitoring」）。
  2. 由于样本不采用系统按需单次选窗机制，而是诱使用户在系统权限面板中永久勾选放行目标应用，一旦开启，后续即可无感跨进程监听所有应用窗口的键盘输入与界面文本。
* **真实诱骗原话 / 界面文案**：

> **【多处 `.nib` 资源明文路径指引】**
> * `"System Preferences > Universal Access."`（中文直译：“系统偏好设置 > 通用访问。”）
> * `"System Preferences>Universal Access"`（中文直译：“系统偏好设置>通用访问”）

![阶段 3 实景（同行为序列系统界面参照）：macOS 系统设置「隐私与安全性 → 输入监听（Input Monitoring）」权限列表与开关授权页参照](../../../../assets/samples/macos/ref_tcc_macos_settings_input_monitoring.png)

#### 阶段 4：后台隐身驻留、静音截屏与浏览器历史/击键窃密

* **行为序列与强迫交互**：
  1. 获权后样本可利用 `LSUIElement` 隐藏 Dock 栏图标实现无感后台驻留，并通过 `_AXUIElementCreateApplication` 创建目标进程辅助功能元素以读取跨应用界面树及敏感输入内容。
  2. 周期性派生命令行执行 **`screencapture -xC -tjpg %@`**（`-x` 禁用系统截屏快门音效防止暴露，`-C` 连同鼠标光标一并抓拍桌面全屏画面为 JPEG）。
  3. 遍历读取 Safari（`~/Library/Safari/History.plist`）、Firefox（`~/Library/Application Support/Firefox/Profiles`）与 Chrome 浏览器历史配置，暂存至 `/tmp/ChromeHistory.tmp`，按 HTML 模板（如 `<b>Site visited on:%@ at:%@ in Safari:</b>…`）整理浏览记录。
  4. 执行 `dscl . -ls /Users home | grep -i /User | awk '{print $1}' > %@` 枚举本机系统账户清单，并调用 `sqlite3_bind_*` / `sqlite3_column_*` 将采集日志写入本地 SQLite 数据库后依托 `Connection.framework` 等内置网络组件通道汇总外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **应用束结构与二进制签名特征**：ZIP 包解包共 193 个成员，核心二进制 `AbkPro`（389,852 字节，`cafebabe` 通用 Mach-O，`i386` 架构，SHA-256 `2b50146c20621741642d039f1e3218ff68e5dbfde8bb9edaa0a560ca890f0970`）；`code_sig` 状态为 `signed: false`（无代码签名、`signing_id` 为空）。
* **Mach-O 导入符号与 `__cstring` 实证**：
  * `_AXUIElementCreateApplication`（Mach-O 导入符号，跨应用辅助功能 UI 访问入口）
  * `_AuthorizationExecuteWithPrivileges`（Mach-O 导入符号，管理员密码弹窗提权 API）
  * `screencapture -xC -tjpg %@`（`__cstring` 明文命令字符串，`-x` 静音、`-C` 含光标）
  * `dscl . -ls /Users home | grep -i /User | awk '{print $1}' > %@`（`__cstring` 枚举本机用户并重定向临时文件）
  * `sqlite3_bind_*` / `sqlite3_column_*`（本地日志 SQLite 读写接口）
* **浏览器历史采集与商业授权外联字符串**：实证命中 Safari `~/Library/Safari/History.plist`、Firefox `~/Library/Application Support/Firefox/Profiles`、Chrome 配置目录、暂存路径 `/tmp/ChromeHistory.tmp` 及格式化字符串 `<b>Site visited on:%@ at:%@ in Safari:</b>…`；外联端点涵盖 `aobo.cc/purchase`、`license.awosoft.com/auth/check/`、`plimus.com/jsp/validateKey.jsp` 与 `checkip.dyndns.org`。
* **双语本地化与第三方组件**：内嵌 AppKit/Cocoa 窗口、`Connection.framework`、`EDCommon`、`EDMessage`、`ShortcutRecorder` 与 `en.lproj` / `zh_CN.lproj` 资源（`Passphrase.nib`、`KTLog.nib`、`ConnectionOpenPanel.nib`、`DropletLauncher.nib`、`Localizable.strings`）。需注意部分长句双语诱导话术及日志回传配置存于未静态展开的 `.nib` 二进制资源或运行时拼接中，未在平面字符串节选中逐字检出。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本档案为本地单包样本静态元数据、Mach-O 符号表与 `__cstring` 逆向分析，关联样本集为 Objective-See macOS Malware Collection（`M2A-01`），原始旧档案未附外部网页报告 URL。
* **真实下载样本**：
  * 完整 SHA-256：`7ee8801e033b886ba13e82719c9571d8aa033c12c9faabac5c26e38eb7cea1a5`
  * 本地样本总库路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/macOS/malicious_samples/payloads/AoboKeylogger_7ee8801e033b886b.zip`
